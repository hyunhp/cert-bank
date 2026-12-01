"""Download the vendor icon packs that build_assets.py needs to add NEW diagram icons.

    python3 tools/diagrams/fetch_icons.py [CACHE_DIR]      # default ~/.cache/cert-bank-icons

The packs are not committed (vendor licences, see tools/diagrams/README.md). Each source is pinned:
the AWS repo to a git commit, each zip to its sha256. A download whose hash differs stops the script
(the vendor replaced the file: check the new pack, then update PACKS). Reruns skip what is already there.
Cache layout (build_assets.py uses it by default when it exists, see pack_dirs):
    aws-mermaid-icons/svg/   Azure_Public_Service_Icons/ in azure/   gcp-legacy/ gcp-core/ gcp-cat/
At the end it prints the build_assets.py command with those folders.
"""
import hashlib, pathlib, shlex, shutil, subprocess, sys, urllib.request, zipfile

DEFAULT_CACHE = pathlib.Path.home() / ".cache/cert-bank-icons"
AWS_REPO = "https://github.com/harmalh/aws-mermaid-icons"
AWS_COMMIT = "e5658b3776190b000bb97e9a2f137feb18a8142d"  # 2025-11-18
# folder in the cache -> (url, sha256 of the zip); pinned 2026-12-01
PACKS = {
    "azure": ("https://arch-center.azureedge.net/icons/Azure_Public_Service_Icons_V25.zip",
              "f293d99252b3638557dd08ccbff9f2529083473d39b373fb2af29a7200351339"),
    "gcp-legacy": ("https://services.google.com/fh/files/misc/google-cloud-legacy-icons.zip",
                   "a6d9d7921758042538b462f03cf64614c2cebd96743b3ed63580a769fc7de3e9"),
    "gcp-core": ("https://services.google.com/fh/files/misc/core-products-icons.zip",
                 "6531a10f58bc599c24d9a455d81dd757c1a03c3c43da9cddf639b859c1c1eece"),
    "gcp-cat": ("https://services.google.com/fh/files/misc/category-icons.zip",
                "e5bc3abd3527dc2500e9bff7f15870783e2c764129c49b7cd4c1b4e105345002"),
}
GCP_ORDER = ["gcp-legacy", "gcp-core", "gcp-cat"]


def pack_dirs(cache=DEFAULT_CACHE):
    """{"aws": [dir], "azure": [dir], "gcp": [dirs]} for the folders present in the cache."""
    cache = pathlib.Path(cache)
    out = {"aws": [cache / "aws-mermaid-icons/svg"], "azure": [cache / "azure"],
           "gcp": [cache / d for d in GCP_ORDER]}
    return {k: [d for d in v if d.is_dir()] for k, v in out.items()}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch_aws(cache):
    repo = cache / "aws-mermaid-icons"
    git = lambda *a: subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=True).stdout.strip()
    if (repo / ".git").is_dir() and git("rev-parse", "HEAD") == AWS_COMMIT:
        print(f"aws: {AWS_COMMIT[:12]} already present")
        return
    shutil.rmtree(repo, ignore_errors=True)
    repo.mkdir(parents=True)
    git("init", "-q")
    git("remote", "add", "origin", AWS_REPO)
    git("fetch", "-q", "--depth", "1", "origin", AWS_COMMIT)
    git("checkout", "-q", "FETCH_HEAD")
    if git("rev-parse", "HEAD") != AWS_COMMIT:
        sys.exit("aws: checkout does not match the pinned commit")
    print(f"aws: fetched {AWS_COMMIT[:12]}")


def safe_extract(zpath, dest):
    """Unzip without letting an entry escape dest (absolute paths, ..)."""
    root = dest.resolve()
    with zipfile.ZipFile(zpath) as z:
        for info in z.infolist():
            target = (dest / info.filename).resolve()
            if target != root and root not in target.parents:
                sys.exit(f"{zpath.name}: unsafe entry {info.filename!r}")
            if pathlib.PurePosixPath(info.filename).name == ".DS_Store":
                continue
            z.extract(info, dest)


def fetch_zip(cache, name, url, want):
    zpath = cache / (name + ".zip")
    dest, stamp = cache / name, cache / name / ".sha256"
    if stamp.exists() and stamp.read_text().strip() == want:
        print(f"{name}: already present")
        return
    if not zpath.exists() or sha256(zpath) != want:
        tmp = zpath.with_suffix(".part")
        with urllib.request.urlopen(url, timeout=120) as r, open(tmp, "wb") as f:
            shutil.copyfileobj(r, f)
        got = sha256(tmp)
        if got != want:
            tmp.unlink()
            sys.exit(f"{name}: sha256 {got} does not match the pinned {want}\n  ({url} changed: review the new pack, "
                     "then update PACKS in tools/diagrams/fetch_icons.py)")
        tmp.replace(zpath)
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir()
    safe_extract(zpath, dest)
    stamp.write_text(want + "\n")
    print(f"{name}: fetched and verified")


def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help")):
        sys.exit(__doc__)
    cache = pathlib.Path(sys.argv[1] if len(sys.argv) == 2 else DEFAULT_CACHE).expanduser().resolve()
    cache.mkdir(parents=True, exist_ok=True)
    fetch_aws(cache)
    for name, (url, want) in PACKS.items():
        fetch_zip(cache, name, url, want)
    d = pack_dirs(cache)
    join = lambda ds: shlex.quote(",".join(str(x) for x in ds))
    if cache == DEFAULT_CACHE.resolve():
        print("\nbuild_assets.py uses this cache by default:\n  python3 tools/diagrams/build_assets.py")
    else:
        print(f"\npython3 tools/diagrams/build_assets.py --aws {join(d['aws'])} --azure {join(d['azure'])} "
              f"--gcp {join(d['gcp'])}")


if __name__ == "__main__":
    main()
