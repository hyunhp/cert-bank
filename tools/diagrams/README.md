# Explanation diagrams

Architecture diagrams shown inside the explanation box after a question is answered.
They are rendered in the browser by `js/diagram.js` from small grid specs in `diagrams/<QID>.json`.

## Files
| Path | Role |
|---|---|
| `js/diagram.js` | Renderer module (layout, icons, edges, tap-to-zoom). Imported lazily by `index.html`. |
| `diagrams/<QID>.json` | One spec per question. |
| `diagrams/index.json` | Manifest: question ids with a diagram + content-hash `version` (cache busting). Generated. |
| `assets/{aws,azure,gcp,generic}-icons.svg` | One icon sprite per vendor, only the icons the specs use. Generated. |
| `tools/diagrams/icons/generic/*.svg` | Hand-made neutral icons (notebook, cluster, pipeline, key, ...) for the generic sprite. |
| `tools/diagrams/src/*.txt` + `dsl.py` | Compact batch sources (one file per category) compiled into `diagrams/<QID>.json`. |
| `tools/diagrams/build_assets.py` | Regenerates the sprite and manifest. Run after any spec or module change. |
| `tools/diagrams/fetch_icons.py` | Downloads the vendor icon packs (pinned, hash-checked) into `~/.cache/cert-bank-icons`. |
| `tools/diagrams/check.py` | Consistency + layout lint in a real browser, optional screenshots. |
| `tools/diagrams/screening/rejected.txt` | Candidates reviewed and deliberately left without a diagram. |
| `tools/diagrams/preview.html` | Renders every diagram with lint results (serve the repo root over HTTP). |
| `tools/diagrams/screening/selection.json` | Which SAA/SAP questions get a diagram and why. |

## Spec format
```json
{
  "id": "Q001025",
  "keyHash": "written by dsl.py: hash of the correct option text(s) the diagram was drawn for",
  "sprite": "azure | [\"gcp\", \"generic\"]  (optional, written by dsl.py; omitted = aws)",
  "title": "Caption shown under the diagram (one or two sentences).",
  "cols": 2, "width": 440, "padRight": 0,
  "groups": [{"id": "vpc", "type": "vpc", "label": "VPC", "rows": [3, 3], "cols": [0, 1]}],
  "nodes":  [{"id": "vgw", "icon": "amazon-vpc-vpn-gateway", "label": "Virtual private gateway", "row": 3, "col": 0.5,
              "implied": "optional: why a service not named in the question is drawn"}],
  "edges":  [{"from": "dxgw", "to": "vgw", "label": "BGP", "style": "dashed", "both": false, "noarrow": false,
              "route": "hv | vh", "via": [[0, 1.66], [3, 1.66]], "labelAt": [2, 1.66]}]
}
```
- Positions are grid cells: `row` from the top, `col` from the left; fractional values sit between cells
  (`col: 0.5` centres a node over two columns, `row: 2.5` lands in the gap between rows 2 and 3).
- Groups span inclusive cell ranges. Nesting is detected automatically; list outer groups first.
- Group types (`GROUP_STYLE` in `js/diagram.js`, `GROUP_TYPES` in `dsl.py`):
  | Vendor | Types |
  |---|---|
  | AWS | `aws-cloud, region, az, vpc, public-subnet, private-subnet, security-group, account, edge` |
  | Azure | `management-group, subscription, resource-group, azure-region, vnet, subnet` |
  | Google Cloud | `organization, project, gcp-region, zone, gcp-vpc, gcp-subnet, perimeter` (VPC Service Controls) |
  | Databricks | `dbx-account, workspace, catalog` (Unity Catalog), `cloud` (customer cloud storage/account) |
  | HashiCorp | `tf-org, tf-workspace` (HCP Terraform), `vault-cluster, vault-namespace` |
  | Any | `onprem, generic` |
  Colours: each vendor's own palette (Azure blue `#0078D4`; Google blue/green/yellow/red with light fills;
  Databricks red `#FF3621`/navy `#1B3139`; Terraform purple `#7B42BC`; Vault yellow). Title text is >= 4.5:1 on
  white; the diagram card is white in light and dark mode.
- Edge endpoints may be node ids or group ids. Labels use `\n` for line breaks.
- Draw only the correct architecture from the explanation. Every service icon must be named in the
  stem, correct option, explanation or services field, or carry an `implied` reason (checked by `check.py`).

## Vendor sprites
| Sprite | Icon names | Source | Used by |
|---|---|---|---|
| `aws` | `amazon-*`, `aws-*` (file stem) | AWS Architecture Icons | AWS exams |
| `azure` | `az-<file name without number>` | Azure Public Service Icons (V25) | AZ-/AI-/SC-/DP- exams |
| `gcp` | `gcp-<product>` (legacy product set); `gcp-u-*` 512 px Unique icons, `gcp-cat-*` Category icons | Google Cloud icon library | GCP- exams |
| `generic` | `gen-*` | hand-made `icons/generic/` + neutral AWS "general resource" glyphs (`GENERIC_FROM_AWS`) | any vendor; Databricks, Terraform, Vault use only these |

- A page loads only the sprites its diagrams need: `js/diagram.js` takes them from the spec (`sprite` + icon
  prefixes) and caches each per URL; `index.html` warms the sprites listed per question in `diagrams/index.json`
  `sprites` (AWS when not listed). Symbol ids are `i-<icon>`, so the prefixes keep sprites from colliding.
- Picking icons: `python3 tools/diagrams/dsl.py --aliases azure` (alias tables `ALIAS`, `AZ_ALIAS`, `GCP_ALIAS`,
  generic names); any other icon of a pack by its full name: `python3 tools/diagrams/build_assets.py --azure DIR --list azure`
  (also `--gcp DIR1,DIR2 --list gcp`, `--list generic`).
- DSL: `@Q007634 sprite=azure` makes bare names resolve in that vendor's aliases, then generic names
  (`users`, `servers`, `table`, ...); `az:vnet`, `gcp:bigquery`, `gen:notebook`, `aws:s3` name a vendor
  explicitly; `az:dns-private-resolver` = any pack icon by file-derived name. Unknown group types are errors.
- Databricks and HashiCorp publish no architecture icon set: use generic icons + text labels, never company
  or product logos. Add a missing generic symbol as a 48x48 stroke SVG (`#232F3E`, width 2) in `icons/generic/`.
- Licensing: Azure icons may be used in architecture diagrams, training and documentation (Microsoft's icon terms,
  `Microsoft_Terms_of_Use.pdf` in the zip; no other rights, don't crop/flip/distort them). Google Cloud icons: the
  icon page (cloud.google.com/icons) offers them "for your diagrams, technical documentation, and more" and states
  no separate licence; use them only for diagrams of Google Cloud. AWS icons are for AWS architecture diagrams (AWS
  Customer Agreement); only the neutral "general resource" glyphs are reused as generics. The packs themselves are
  never committed: only the icons a spec uses end up in the sprites.

## Icon packs
```bash
python3 tools/diagrams/fetch_icons.py            # -> ~/.cache/cert-bank-icons (or: fetch_icons.py DIR)
```
| Cache folder | Source | Pin |
|---|---|---|
| `aws-mermaid-icons/svg` | github.com/harmalh/aws-mermaid-icons | git commit `AWS_COMMIT` |
| `azure` | Azure_Public_Service_Icons_V25.zip (arch-center.azureedge.net) | sha256 in `PACKS` |
| `gcp-legacy`, `gcp-core`, `gcp-cat` | google-cloud-legacy-icons.zip, core-products-icons.zip, category-icons.zip (services.google.com) | sha256 in `PACKS` |
- A hash mismatch stops the script (the vendor replaced the file): review the new pack, update `PACKS`, rebuild and
  check that existing sprites change only where intended. Reruns skip packs already present.
- `build_assets.py` takes any pack not given on the command line from `~/.cache/cert-bank-icons`; for another
  folder, `fetch_icons.py` prints the full `--aws/--azure/--gcp` command.
- Check (2026-12-01): a fresh fetch + `build_assets.py` with the old sprites deleted rebuilds all four sprites and
  `diagrams/index.json` byte-identical.

## What `check.py` verifies
- The spec's `keyHash` (written by `dsl.py`: hash of the question's correct option text(s) when it was drawn) still
  matches the question. When an answer changes, redraw the diagram or confirm it still fits, then
  `python3 tools/diagrams/dsl.py --confirm <QID>` (a plain recompile keeps the old hash unless the drawing changed).
- Every service icon is named in the question (stem, correct option, explanation, services) or has an `implied` reason.
  Terms: `ICON_TERMS` (AWS), `VENDOR_TERMS` (Azure/GCP overrides), otherwise built from the file name
  (`az-azure-cosmos-db` -> "cosmos db"; plural and generic words like "profiles"/"services" dropped). `gen-*` icons are not checked.
- Every icon exists in its vendor sprite, the spec's `sprite` matches its icons, and group types exist in `GROUP_STYLE`.
- Nothing is drawn outside the canvas; labels don't overlap each other or icons.
- Edges don't run through other icons, node labels or group titles, don't sit on top of each other,
  and aren't hidden by their own label; edge labels don't cover other edges.
- Icons don't straddle a group border and node labels stay inside their group.

The renderer places edge labels itself: on the longest segment when there is room, otherwise beside the
line (right/left for vertical lines, above/below for horizontal ones), avoiding icons, labels and other edges.

## Workflow
```bash
python3 tools/diagrams/dsl.py                                     # src/*.txt -> diagrams/*.json
python3 tools/diagrams/fetch_icons.py                             # once per machine: icon packs -> ~/.cache
python3 tools/diagrams/build_assets.py                            # sprites + manifest (packs from the cache)
python3 tools/diagrams/check.py --shots /tmp/diagram-shots        # must print OK
python3 tools/tests/diagrams_site_test.py                               # must print FAILS: []
```
`build_assets.py` without some or all packs still works: icons already in a sprite are reused, so
only brand-new icons need their pack. Samples per vendor: `src/v-samples.txt`.
Icons: official [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/), taken from the
`svg/` folder of github.com/harmalh/aws-mermaid-icons; [Azure Public Service Icons](https://learn.microsoft.com/azure/architecture/icons/);
[Google Cloud icons](https://cloud.google.com/icons) (legacy product icons + Unique + Category sets).
