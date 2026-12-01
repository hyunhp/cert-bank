"""Build the icon sprites used by diagrams and diagrams/index.json (manifest).

Run after adding/editing any diagrams/<QID>.json or js/diagram.js:
    python3 tools/diagrams/build_assets.py [AWS_DIR] [--aws DIR] [--azure DIR] [--gcp DIR1,DIR2]
Icon packs: `python3 tools/diagrams/fetch_icons.py` downloads them (pinned, hash-checked) into
~/.cache/cert-bank-icons; a pack folder not given on the command line is taken from there when present.

One sprite per vendor, so a vendor's diagrams never download another vendor's icons:
| sprite                   | icon names (spec "icon")      | source                                              |
| assets/aws-icons.svg     | amazon-* / aws-* (file stem)  | AWS Architecture Icons (svg/ of harmalh/aws-mermaid-icons) |
| assets/azure-icons.svg   | az-<file name without number> | Azure Public Service Icons (any folder layout)     |
| assets/gcp-icons.svg     | gcp-<product>, gcp-u-*, gcp-cat-* | Google Cloud icons (legacy product folders, Unique, Category) |
| assets/generic-icons.svg | gen-*                         | tools/diagrams/icons/generic/*.svg (hand-made) + GENERIC_FROM_AWS |
`python3 tools/diagrams/build_assets.py --list azure` prints every icon name a pack provides.
Only icons referenced by a spec are copied into a sprite. Without an icon pack (e.g. on another PC) icons
already present in the current sprite are reused, so edits to js/diagram.js or the specs can still be
re-versioned; only brand-new icons need the pack.
The manifest `version` is a content hash of the module, all sprites and specs; index.html appends it as
?v= to every diagram request so GitHub Pages caching never mixes old and new files. `sprites` lists, per
question id, the sprites a non-AWS diagram needs (AWS-only diagrams are not listed).
"""
import argparse, hashlib, json, pathlib, re, sys

from fetch_icons import pack_dirs

ROOT = pathlib.Path(__file__).resolve().parents[2]
SPECS = ROOT / "diagrams"
MODULE = ROOT / "js/diagram.js"
GENERIC_DIR = ROOT / "tools/diagrams/icons/generic"
SPRITES = {  # name -> (file, icon-name prefix); keep in step with SPRITE_PREFIX in js/diagram.js
    "aws": (ROOT / "assets/aws-icons.svg", ""),
    "azure": (ROOT / "assets/azure-icons.svg", "az-"),
    "gcp": (ROOT / "assets/gcp-icons.svg", "gcp-"),
    "generic": (ROOT / "assets/generic-icons.svg", "gen-"),
}
# Neutral AWS "general resource" glyphs reused as generic icons (no product or company is depicted).
GENERIC_FROM_AWS = {
    "gen-users": "aws-users-48-light", "gen-user": "aws-user-48-light", "gen-client": "aws-client-48-light",
    "gen-mobile": "aws-mobile-client-48-light", "gen-app": "aws-generic-application-48-light",
    "gen-server": "aws-server-48-light", "gen-servers": "aws-servers-48-light", "gen-internet": "aws-internet-48-light",
    "gen-database": "aws-database-48-light", "gen-document": "aws-document-48-light", "gen-documents": "aws-documents-48-light",
    "gen-logs": "aws-logs-48-light", "gen-git": "aws-git-repository-48-light", "gen-code": "aws-source-code-48-light",
    "gen-gear": "aws-gear-48-light", "gen-credentials": "aws-credentials-48-light", "gen-padlock": "aws-ssl-padlock-48-light",
    "gen-office": "aws-office-building-48-light", "gen-folder": "aws-folder-48-light", "gen-globe": "aws-globe-48-light",
    "gen-metrics": "aws-metrics-48-light", "gen-json": "aws-json-script-48-light", "gen-sdk": "aws-sdk-48-light",
    "gen-alert": "aws-alert-48-light", "gen-email": "aws-email-48-light", "gen-firewall": "aws-firewall-48-light",
    "gen-search": "aws-magnifying-glass-48-light", "gen-console": "aws-management-console-48-light",
    "gen-disk": "aws-disk-48-light", "gen-saml": "aws-saml-token-48-light", "gen-auth-user": "aws-authenticated-user-48-light",
    "gen-data-stream": "aws-data-stream-48-light", "gen-data-table": "aws-data-table-48-light",
}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def sprite_of(icon):
    for name, (_, prefix) in SPRITES.items():
        if prefix and icon.startswith(prefix):
            return name
    return "aws"


def index_aws(dirs):
    return {p.stem: p for d in dirs for p in sorted(d.glob("*.svg"))}


def index_azure(dirs):
    """10061-icon-service-Virtual-Networks.svg -> az-virtual-networks (first file wins; duplicates sit in several folders)."""
    out = {}
    for d in dirs:
        for p in sorted(d.rglob("*.svg")):
            out.setdefault("az-" + slug(re.sub(r"^\d+-", "", p.stem.split("icon-service-", 1)[-1])), p)
    return out


def index_gcp(dirs):
    """Legacy product icons bigquery/bigquery.svg -> gcp-bigquery; 512px Unique Icons -> gcp-u-<name>;
    Category Icons -> gcp-cat-<name>."""
    out = {}
    for d in dirs:
        for p in sorted(d.rglob("*.svg")):
            m = re.match(r"(.+?)-512-color", p.stem)
            if m:
                kind = "cat" if "Category Icons" in p.parts else "u"
                out.setdefault(f"gcp-{kind}-{slug(m.group(1))}", p)
            elif p.parent.name == p.stem:
                out.setdefault("gcp-" + slug(p.stem), p)
    return out


def index_generic(aws_index):
    out = {"gen-" + p.stem: p for p in sorted(GENERIC_DIR.glob("*.svg"))}
    for gen, aws in GENERIC_FROM_AWS.items():
        if aws in aws_index:
            out[gen] = aws_index[aws]
    return out


def old_symbols(path):
    """<symbol> elements of a current sprite by icon name (fallback when the icon pack is absent)."""
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    return {m.group(1): m.group(0) for m in re.finditer(r'<symbol id="i-([^"]+)".*?</symbol>', text, re.S)}


def inline_classes(inner, name):
    """Move <style> class rules onto the elements (a sprite's <style> would apply to the whole page)."""
    rules = {}
    for css in re.findall(r"<style[^>]*>(.*?)</style>", inner, re.S):
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        for sels, decl in re.findall(r"([^{}]+)\{([^}]*)\}", css):
            decl = decl.strip().rstrip(";")
            for sel in sels.split(","):
                sel = sel.strip()
                if not re.fullmatch(r"\.[\w-]+", sel):
                    raise SystemExit(f"{name}: unsupported CSS selector {sel!r}")
                rules[sel[1:]] = (rules.get(sel[1:], "") + ";" + decl).strip(";")
    inner = re.sub(r"<style[^>]*>.*?</style>", "", inner, flags=re.S)

    def tag(m):
        t = m.group(0)
        cm = re.search(r'\sclass="([^"]*)"', t)
        if not cm:
            return t
        decl = ";".join(rules[c] for c in cm.group(1).split() if c in rules)
        t = t.replace(cm.group(0), "")
        if not decl:
            return t
        if ' style="' in t:
            return t.replace(' style="', f' style="{decl};', 1)
        return re.sub(r"^<([\w:-]+)", lambda x: f'<{x.group(1)} style="{decl}"', t)
    return re.sub(r"<[a-zA-Z][^>]*>", tag, inner)


def symbol(name, path):
    raw = path.read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', raw).group(1)
    inner = re.search(r"<svg[^>]*>(.*)</svg>", raw, re.S).group(1)
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
    inner = re.sub(r"<desc>.*?</desc>", "", inner, flags=re.S)
    if "<style" in inner or ' class="' in inner:
        inner = inline_classes(inner, name)
    # keep internal references working but make ids unique per icon
    ids = set(re.findall(r'\sid="([^"]+)"', inner))
    referenced = {i for i in ids if f"#{i}" in inner}
    for i in referenced:
        inner = inner.replace(f'id="{i}"', f'id="i-{name}--{i}"').replace(f"#{i})", f"#i-{name}--{i})").replace(f'"#{i}"', f'"#i-{name}--{i}"')
    inner = re.sub(r'\sid="(?!i-)[^"]*"', "", inner)
    inner = re.sub(r"\s+", " ", inner).strip()
    return f'<symbol id="i-{name}" viewBox="{vb}">{inner}</symbol>'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("aws_dir", nargs="?", help="AWS icon pack svg/ folder (same as --aws)")
    ap.add_argument("--aws", help="AWS icon pack svg/ folder")
    ap.add_argument("--azure", help="Azure Public Service Icons folder(s), comma-separated")
    ap.add_argument("--gcp", help="Google Cloud icon folder(s), comma-separated")
    ap.add_argument("--list", choices=list(SPRITES), help="print the icon names a pack provides and exit")
    a = ap.parse_args()
    cached = pack_dirs()  # fetch_icons.py cache; used for any pack not given on the command line
    dirs = lambda s, k: [pathlib.Path(x) for x in s.split(",") if x] if s else cached[k]
    aws_idx = index_aws(dirs(a.aws or a.aws_dir, "aws"))
    sources = {"aws": aws_idx, "azure": index_azure(dirs(a.azure, "azure")), "gcp": index_gcp(dirs(a.gcp, "gcp")),
               "generic": index_generic(aws_idx)}
    if a.list:
        print("\n".join(sorted(sources[a.list])))
        return

    specs = sorted(SPECS.glob("Q*.json"))
    used = {k: set() for k in SPRITES}
    ids, need = [], {}
    for p in specs:
        spec = json.loads(p.read_text(encoding="utf-8"))
        assert spec["id"] == p.stem, f"{p.name}: id mismatch"
        ids.append(spec["id"])
        names = set()
        for n in spec.get("nodes", []):
            names.add(sprite_of(n["icon"]))
            used[sprite_of(n["icon"])].add(n["icon"])
        declared = spec.get("sprite", "aws")
        declared = {declared} if isinstance(declared, str) else set(declared)
        if names and names != declared:
            sys.exit(f"{p.name}: \"sprite\" is {sorted(declared)} but its icons need {sorted(names)} (recompile with dsl.py)")
        if names and names != {"aws"}:
            need[spec["id"]] = sorted(names)

    sizes = []
    for name, (path, _) in SPRITES.items():
        old = old_symbols(path)
        missing = sorted(u for u in used[name] if u not in sources[name] and u not in old)
        if missing:
            sys.exit(f"missing {name} icons (run tools/diagrams/fetch_icons.py or pass the icon pack folder): {missing}")
        if not used[name] and name != "aws":
            if path.exists():
                path.unlink()
            continue
        body = "".join(symbol(u, sources[name][u]) if u in sources[name] else old[u] for u in sorted(used[name]))
        path.parent.mkdir(exist_ok=True)
        path.write_text('<svg xmlns="http://www.w3.org/2000/svg">' + body + "</svg>\n", encoding="utf-8", newline="\n")
        sizes.append(f"{path.name} {len(used[name])} icons {path.stat().st_size / 1024:.1f} KB")

    h = hashlib.sha1()
    for p in [MODULE, *(s for s, _ in SPRITES.values() if s.exists()), *specs]:
        h.update(p.read_bytes())
    manifest = {"version": h.hexdigest()[:10], "ids": ids}
    if need:
        manifest["sprites"] = need
    (SPECS / "index.json").write_text(json.dumps(manifest, indent=0) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(ids)} diagrams, version {manifest['version']}; " + "; ".join(sizes))


if __name__ == "__main__":
    main()
