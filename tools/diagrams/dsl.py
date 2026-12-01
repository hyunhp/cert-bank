"""Batch authoring: compile compact diagram sources (tools/diagrams/src/*.txt) into diagrams/<QID>.json.

    python3 tools/diagrams/dsl.py            # compile every src file
    python3 tools/diagrams/dsl.py multi.txt  # compile one file
    python3 tools/diagrams/dsl.py --confirm Q001050   # also accept Q001050's changed answer (see "Key hash")

Source format (one block per question, blocks separated by a line starting with @):
    @Q001050 cols=2 w=440 pr=0
    T Route 53 checks the primary endpoint and fails DNS over to the standby Region.
    G ra region "us-east-1 (primary)" 1-2 0          # id type "label" rows cols   (a-b = range, a = single)
    N r53 route53 "Route 53\nfailover" 0 0.5         # id icon "label" row col
    N alb1 alb "ALB" 1 0 ! standard web entry point   # "! reason" marks an implied node
    E r53>alb1 "healthy" hv                           # from>to  options: "label" -- <> x hv vh @r,c via=r,c;r,c
Comments start with #. Icon may be an alias from ALIAS or a full icon file name.

Other vendors (one sprite per vendor, see README "Vendor sprites"):
    @Q007634 cols=3 sprite=azure      # bare icon names resolve in that vendor's aliases, then generic names
    N fd frontdoor "Front Door" 0 1    # = az:frontdoor -> az-front-door-and-cdn-profiles
    N u gen:users "Users" 0 0          # explicit vendor prefix: aws: az: gcp: gen:
    N x az:dns-private-resolver "..."  # any icon of the pack by file-derived name (build_assets.py --list azure)
`python3 tools/diagrams/dsl.py --aliases [aws|azure|gcp|generic]` prints the alias tables.

Key hash: every spec stores "keyHash", a hash of the question's correct option text(s) when the diagram was drawn
(read from data/). check.py fails when the keyed text has changed since. A recompile keeps the stored hash unless the
drawing itself changed or the id is confirmed: after checking that the diagram still fits the new answer, run
    python3 tools/diagrams/dsl.py --confirm Q001050,Q002200
"""
import hashlib, json, pathlib, re, shlex, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_assets import GENERIC_DIR, GENERIC_FROM_AWS, SPRITES, sprite_of

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "tools/diagrams/src"
OUT = ROOT / "diagrams"

ALIAS = {
    "users": "aws-users-48-light", "user": "aws-user-48-light", "client": "aws-client-48-light",
    "mobile": "aws-mobile-client-48-light", "app": "aws-generic-application-48-light",
    "server": "aws-server-48-light", "servers": "aws-servers-48-light", "internet": "aws-internet-48-light",
    "router": "amazon-vpc-customer-gateway", "cgw": "amazon-vpc-customer-gateway",
    "vgw": "amazon-vpc-vpn-gateway", "igw": "amazon-vpc-internet-gateway", "nat": "amazon-vpc-nat-gateway",
    "vpc": "amazon-virtual-private-cloud", "tgw": "aws-transit-gateway", "dx": "aws-direct-connect",
    "dxgw": "aws-direct-connect-gateway", "vpn": "aws-site-to-site-vpn", "privatelink": "aws-privatelink",
    "endpoint": "amazon-vpc-endpoints", "resolver": "amazon-route-53-resolver", "route53": "amazon-route-53",
    "cloudfront": "amazon-cloudfront", "ga": "aws-global-accelerator", "waf": "aws-waf", "shield": "aws-shield",
    "alb": "aws-elastic-load-balancing-application-load-balancer",
    "nlb": "aws-elastic-load-balancing-network-load-balancer",
    "gwlb": "aws-elastic-load-balancing-gateway-load-balancer", "elb": "aws-elastic-load-balancing",
    "ec2": "amazon-ec2", "asg": "amazon-ec2-auto-scaling", "lambda": "aws-lambda", "ecs": "amazon-elastic-container-service",
    "fargate": "aws-fargate", "eks": "amazon-elastic-kubernetes-service", "batch": "aws-batch",
    "s3": "amazon-simple-storage-service", "glacier": "amazon-simple-storage-service-glacier",
    "efs": "amazon-efs", "ebs": "amazon-elastic-block-store", "fsx": "amazon-fsx", "lustre": "amazon-fsx-for-lustre",
    "sgw": "aws-storage-gateway", "datasync": "aws-datasync", "snowball": "aws-snowball-edge",
    "transfer": "aws-transfer-family",
    "rds": "amazon-rds", "aurora": "amazon-aurora", "dynamodb": "amazon-dynamodb", "dax": "amazon-dynamodb-amazon-dynamodb-accelerator",
    "elasticache": "amazon-elasticache", "redis": "amazon-elasticache-elasticache-for-redis", "rdsproxy": "amazon-rds-proxy-instance",
    "sqs": "amazon-simple-queue-service", "sns": "amazon-simple-notification-service", "eventbridge": "amazon-eventbridge",
    "stepfn": "aws-step-functions", "apigw": "amazon-api-gateway", "kinesis": "amazon-kinesis-data-streams",
    "glue": "aws-glue", "athena": "amazon-athena", "quicksight": "amazon-quicksight", "lakeformation": "aws-lake-formation",
    "emr": "amazon-emr",
    "iam": "aws-identity-and-access-management", "role": "aws-identity-access-management-role", "sts": "aws-identity-access-management-aws-sts",
    "idc": "aws-iam-identity-center", "cognito": "amazon-cognito", "directory": "aws-directory-service",
    "adconnector": "aws-directory-service-ad-connector", "kms": "aws-key-management-service", "secrets": "aws-secrets-manager",
    "acm": "aws-certificate-manager", "guardduty": "amazon-guardduty", "securityhub": "aws-security-hub",
    "cloudtrail": "aws-cloudtrail", "config": "aws-config", "org": "aws-organizations", "account": "aws-organizations-account",
    "mgmt": "aws-organizations-management-account", "ou": "aws-organizations-organizational-unit", "ram": "aws-resource-access-manager",
    "stacksets": "aws-cloudformation", "cfn": "aws-cloudformation", "codepipeline": "aws-codepipeline", "codedeploy": "aws-codedeploy",
    "backup": "aws-backup", "vault": "aws-backup-backup-vault", "vaultlock": "aws-backup-vault-lock", "drs": "aws-elastic-disaster-recovery", "dms": "aws-database-migration-service",
    "sct": "aws-database-migration-service-database-migration-workflow-or-job", "mgn": "aws-application-migration-service",
    "ssm": "aws-systems-manager", "session": "aws-systems-manager-session-manager", "cloudwatch": "amazon-cloudwatch",
    "firewall": "aws-network-firewall", "nfwep": "aws-network-firewall-endpoints", "fw": "aws-firewall-48-light",
    "nacl": "amazon-vpc-network-access-control-list", "peering": "amazon-vpc-peering-connection", "rt": "amazon-vpc-router",
    "ebsvol": "amazon-elastic-block-store-volume", "fms": "aws-firewall-manager", "firehose": "amazon-data-firehose",
    "cloudwan": "aws-cloud-wan", "transcribe": "amazon-transcribe", "polly": "amazon-polly", "q": "amazon-q", "devopsguru": "amazon-devops-guru", "textract": "amazon-textract", "comprehend": "amazon-comprehend", "wavelength": "aws-wavelength",
    "outposts": "aws-outposts-family", "kb": "amazon-bedrock", "crawler": "aws-glue-crawler", "appflow": "amazon-appflow", "redshift": "amazon-redshift", "ddbstream": "amazon-dynamodb-stream",
    "catalog": "aws-glue-data-catalog", "databrew": "aws-glue-databrew", "mwaa": "amazon-managed-workflows-for-apache-airflow",
    "sagemaker": "amazon-sagemaker-ai", "bedrock": "amazon-bedrock", "msk": "amazon-managed-streaming-for-apache-kafka", "opensearch": "amazon-opensearch-service", "health": "aws-health-dashboard", "pipes": "amazon-eventbridge-pipes",
    "synthetics": "amazon-cloudwatch-synthetics", "codeartifact": "aws-codeartifact", "imagebuilder": "amazon-ec2-image-builder", "appconfig": "aws-appconfig",
    "ecr": "amazon-elastic-container-registry", "arc": "amazon-application-recovery-controller", "codecommit": "aws-codecommit", "signer": "aws-signer", "hsm": "aws-cloudhsm", "objlock": "amazon-simple-storage-service-s3-object-lock", "codebuild": "aws-codebuild", "chatbot": "aws-chatbot", "detective": "amazon-detective", "macie": "amazon-macie",
    "inspector": "amazon-inspector", "seclake": "amazon-security-lake", "controltower": "aws-control-tower", "lattice": "amazon-vpc-lattice", "pca": "aws-certificate-manager-certificate-authority", "flowlogs": "amazon-vpc-flow-logs", "tgwatt": "aws-transit-gateway-attachment", "ap": "amazon-simple-storage-service-general-access-points", "dnsfw": "amazon-route-53-resolver-dns-firewall",
}

# Azure Public Service Icons (build_assets.py --list azure shows every name)
AZ_ALIAS = {
    "vnet": "az-virtual-networks", "subnet": "az-subnet", "vm": "az-virtual-machine", "vmss": "az-vm-scale-sets",
    "nic": "az-network-interfaces", "nsg": "az-network-security-groups", "asg": "az-application-security-groups",
    "firewall": "az-firewalls", "fwpolicy": "az-azure-firewall-policy", "fwmanager": "az-azure-firewall-manager",
    "vpngw": "az-virtual-network-gateways", "ergw": "az-virtual-network-gateways", "lng": "az-local-network-gateways",
    "er": "az-expressroute-circuits", "erdirect": "az-expressroute-direct", "vwan": "az-virtual-wans", "vhub": "az-virtual-wan-hub",
    "lb": "az-load-balancers", "appgw": "az-application-gateways", "waf": "az-web-application-firewall-policies-waf",
    "frontdoor": "az-front-door-and-cdn-profiles", "cdn": "az-cdn-profiles", "tm": "az-traffic-manager-profiles",
    "pe": "az-private-endpoints", "privatelink": "az-private-link", "pls": "az-private-link-service",
    "dns": "az-dns-zones", "resolver": "az-dns-private-resolver", "bastion": "az-bastions", "nat": "az-nat",
    "pip": "az-public-ip-addresses", "rt": "az-route-tables", "ddos": "az-ddos-protection-plans", "peering": "az-peerings",
    "watcher": "az-network-watcher", "routeserver": "az-virtual-router", "avnm": "az-network-managers",
    "appservice": "az-app-services", "plan": "az-app-service-plans", "functions": "az-function-apps",
    "aks": "az-kubernetes-services", "aca": "az-worker-container-app", "acaenv": "az-container-apps-environments",
    "aci": "az-container-instances", "acr": "az-container-registries", "batch": "az-batch-accounts",
    "storage": "az-storage-accounts", "blob": "az-blob-block", "container": "az-storage-container",
    "files": "az-storage-azure-files", "queue": "az-storage-queue", "table": "az-table", "disk": "az-disks",
    "netapp": "az-azure-netapp-files", "databox": "az-data-box", "filesync": "az-storage-sync-services",
    "sql": "az-sql-database", "sqlserver": "az-sql-server", "sqlmi": "az-sql-managed-instance", "elasticpool": "az-sql-elastic-pools",
    "cosmos": "az-azure-cosmos-db", "redis": "az-cache-redis", "mysql": "az-azure-database-mysql-server",
    "postgres": "az-azure-database-postgresql-server",
    "eventhubs": "az-event-hubs", "eventgrid": "az-event-grid-topics", "systemtopic": "az-system-topic",
    "servicebus": "az-azure-service-bus", "logicapps": "az-logic-apps", "apim": "az-api-management-services",
    "adf": "az-data-factories", "synapse": "az-azure-synapse-analytics", "databricks": "az-azure-databricks",
    "asa": "az-stream-analytics-jobs", "adx": "az-azure-data-explorer-clusters", "purview": "az-azure-data-catalog",
    "keyvault": "az-key-vaults", "mi": "az-managed-identities", "entrausers": "az-users", "entragroups": "az-groups",
    "enterpriseapps": "az-enterprise-applications", "appreg": "az-app-registrations", "ca": "az-conditional-access",
    "pim": "az-entra-privleged-identity-management", "domainservices": "az-entra-domain-services",
    "monitor": "az-monitor", "law": "az-log-analytics-workspaces", "appinsights": "az-application-insights",
    "alerts": "az-alerts", "dcr": "az-data-collection-rules", "sentinel": "az-azure-sentinel",
    "defender": "az-microsoft-defender-for-cloud", "policy": "az-policy", "mg": "az-management-groups",
    "sub": "az-subscriptions", "rg": "az-resource-groups", "lighthouse": "az-azure-lighthouse", "advisor": "az-advisor",
    "backup": "az-backup-vault", "rsv": "az-recovery-services-vaults", "migrate": "az-azure-migrate", "arc": "az-azure-arc",
    "avd": "az-azure-virtual-desktop", "openai": "az-azure-openai", "aml": "az-azure-machine-learning",
    "foundry": "az-ai-foundry", "search": "az-cognitive-search", "aiservices": "az-cognitive-services",
    "devops": "az-azure-devops", "datagw": "az-on-premises-data-gateways", "costmgmt": "az-cost-management",
}
# Google Cloud icons (legacy product set; gcp-u-* = 512 px Unique icons, gcp-cat-* = Category icons)
GCP_ALIAS = {
    "vpc": "gcp-virtual-private-cloud", "gce": "gcp-compute-engine", "vm": "gcp-compute-engine",
    "gke": "gcp-google-kubernetes-engine", "run": "gcp-cloud-run", "functions": "gcp-cloud-functions",
    "appengine": "gcp-app-engine", "batch": "gcp-batch", "lb": "gcp-cloud-load-balancing", "cdn": "gcp-cloud-cdn",
    "armor": "gcp-cloud-armor", "dns": "gcp-cloud-dns", "nat": "gcp-cloud-nat", "router": "gcp-cloud-router",
    "vpn": "gcp-cloud-vpn", "interconnect": "gcp-cloud-interconnect", "partner": "gcp-partner-interconnect",
    "psc": "gcp-private-service-connect", "firewall": "gcp-cloud-firewall-rules", "ncc": "gcp-network-connectivity-center",
    "ids": "gcp-cloud-ids", "iap": "gcp-identity-aware-proxy", "iam": "gcp-identity-and-access-management",
    "kms": "gcp-key-management-service", "hsm": "gcp-cloud-hsm", "ekm": "gcp-cloud-ekm", "secrets": "gcp-secret-manager",
    "scc": "gcp-security-command-center", "acm": "gcp-access-context-manager", "dlp": "gcp-data-loss-prevention-api",
    "beyondcorp": "gcp-beyondcorp", "wif": "gcp-workload-identity-pool", "binauthz": "gcp-binary-authorization",
    "cas": "gcp-certificate-authority-service", "audit": "gcp-cloud-audit-logs",
    "gcs": "gcp-cloud-storage", "bigquery": "gcp-bigquery", "bigtable": "gcp-bigtable", "spanner": "gcp-cloud-spanner",
    "sql": "gcp-cloud-sql", "firestore": "gcp-firestore", "memorystore": "gcp-memorystore", "filestore": "gcp-filestore",
    "pd": "gcp-persistent-disk", "pubsub": "gcp-pubsub", "dataflow": "gcp-dataflow", "dataproc": "gcp-dataproc",
    "composer": "gcp-cloud-composer", "datafusion": "gcp-cloud-data-fusion", "dataplex": "gcp-dataplex",
    "datastream": "gcp-datastream", "looker": "gcp-looker", "vertex": "gcp-vertexai", "dms": "gcp-database-migration-service",
    "transfer": "gcp-transfer", "logging": "gcp-cloud-logging", "monitoring": "gcp-cloud-monitoring",
    "build": "gcp-cloud-build", "deploy": "gcp-cloud-deploy", "ar": "gcp-artifact-registry", "scheduler": "gcp-cloud-scheduler",
    "tasks": "gcp-cloud-tasks", "eventarc": "gcp-eventarc", "workflows": "gcp-workflows",
    "apigee": "gcp-apigee-api-platform", "apigw": "gcp-cloud-api-gateway", "apis": "gcp-cloud-apis",
    "project": "gcp-project", "billing": "gcp-billing", "generic": "gcp-cloud-generic",
}
VENDORS = {  # DSL prefix -> (sprite, alias table)
    "aws": ("aws", ALIAS), "az": ("azure", AZ_ALIAS), "azure": ("azure", AZ_ALIAS),
    "gcp": ("gcp", GCP_ALIAS), "gen": ("generic", {}), "generic": ("generic", {}),
}
GENERIC = {p.stem for p in GENERIC_DIR.glob("*.svg")} | {g[4:] for g in GENERIC_FROM_AWS}
GROUP_TYPES = {  # keep in step with GROUP_STYLE in js/diagram.js
    "aws-cloud", "region", "az", "vpc", "public-subnet", "private-subnet", "security-group", "onprem", "edge", "account", "generic",
    "subscription", "resource-group", "vnet", "subnet", "azure-region", "management-group",
    "organization", "project", "gcp-vpc", "gcp-subnet", "gcp-region", "zone", "perimeter",
    "dbx-account", "workspace", "catalog", "cloud", "tf-org", "tf-workspace", "vault-cluster", "vault-namespace",
}


def resolve_icon(icon, default="aws"):
    """Map a DSL icon (alias, vendor:alias, vendor:file-name or full icon name) to the sprite icon name."""
    explicit = ":" in icon
    vendor, name = icon.split(":", 1) if explicit else (default, icon)
    if vendor not in VENDORS:
        raise ValueError(f"unknown icon vendor {vendor!r} in {icon!r}")
    sprite, table = VENDORS[vendor]
    if sprite == "aws":
        return table.get(name, name)
    prefix = SPRITES[sprite][1]
    if name in table:
        return table[name]
    if name.startswith(prefix):
        return name
    if sprite == "generic" or not explicit:
        if name in GENERIC:
            return "gen-" + name
        if sprite == "generic":
            raise ValueError(f"unknown generic icon {icon!r} (have: {', '.join(sorted(GENERIC))})")
    return prefix + name


_keyed = None
def keyed_texts():
    """{question id: its correct option texts} over every exam file in data/."""
    global _keyed
    if _keyed is None:
        _keyed = {}
        for f in (ROOT / "data").glob("*.json"):
            if re.fullmatch(r"[A-Z]+(?:-[A-Z0-9]+)+\.json", f.name):
                for q in json.loads(f.read_text(encoding="utf-8")):
                    _keyed[q["id"]] = [c["text"] for c in q["choices"] if c["key"] in q["correctKeys"]]
    return _keyed


def key_hash(texts):
    """Short hash of a question's correct option text(s); order and whitespace do not count."""
    norm = sorted(re.sub(r"\s+", " ", t).strip() for t in texts)
    return hashlib.sha1("\n".join(norm).encode("utf-8")).hexdigest()[:12]


def with_key_hash(spec, old, confirm):
    """The spec with "keyHash" after its id: the current answer's hash for a new or redrawn diagram or a confirmed id,
    else the stored one (so check.py keeps reporting a changed answer until someone looks at the drawing)."""
    texts = keyed_texts().get(spec["id"])
    drawing = lambda d: {k: v for k, v in d.items() if k != "keyHash"}
    if texts is None:
        h = (old or {}).get("keyHash")
    elif old is None or "keyHash" not in old or drawing(old) != spec or spec["id"] in confirm:
        h = key_hash(texts)
    else:
        h = old["keyHash"]
    out = {"id": spec["id"]}
    if h:
        out["keyHash"] = h
    out.update({k: v for k, v in spec.items() if k != "id"})
    return out


def parse_range(s):
    a, _, b = s.partition("-")
    return [float(a) if "." in a else int(a), float(b) if "." in b else int(b)] if b else [int(a), int(a)]


def num(s):
    return float(s) if "." in s else int(s)


def parse_block(lines):
    head = shlex.split(lines[0][1:])
    spec = {"id": head[0]}
    default = "aws"
    for kv in head[1:]:
        k, v = kv.split("=")
        if k == "sprite":
            if v not in VENDORS:
                raise ValueError(f"{spec['id']}: unknown sprite {v!r}")
            default = v
            continue
        spec[{"cols": "cols", "w": "width", "pr": "padRight"}[k]] = int(v)
    groups, nodes, edges = [], [], []
    for raw in lines[1:]:
        line = raw.split(" #")[0].rstrip() if not raw.lstrip().startswith("T ") else raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        kind, rest = line.strip().split(" ", 1)
        if kind == "T":
            spec["title"] = rest.strip()
            continue
        implied = None
        if kind == "N" and " ! " in rest:
            rest, implied = rest.split(" ! ", 1)
        tok = shlex.split(rest)
        if kind == "G":
            gid, gtype, label, rows, cols = tok
            if gtype not in GROUP_TYPES:
                raise ValueError(f"{spec['id']}: unknown group type {gtype!r}")
            groups.append({"id": gid, "type": gtype, "label": label, "rows": parse_range(rows), "cols": parse_range(cols)})
        elif kind == "N":
            nid, icon, label, row, col = tok
            n = {"id": nid, "icon": resolve_icon(icon, default), "label": label.replace("\\n", "\n"), "row": num(row), "col": num(col)}
            if implied:
                n["implied"] = implied.strip()
            nodes.append(n)
        elif kind == "E":
            a, b = tok[0].split(">")
            e = {"from": a, "to": b}
            for t in tok[1:]:
                if t == "--": e["style"] = "dashed"
                elif t == "<>": e["both"] = True
                elif t == "x": e["noarrow"] = True
                elif t in ("hv", "vh"): e["route"] = t
                elif t.startswith("@"): e["labelAt"] = [num(v) for v in t[1:].split(",")]
                elif t.startswith("via="): e["via"] = [[num(v) for v in p.split(",")] for p in t[4:].split(";")]
                else: e["label"] = t.replace("\\n", "\n")
            edges.append(e)
        else:
            raise ValueError(f"{spec['id']}: unknown line {raw!r}")
    sprites = sorted({sprite_of(n["icon"]) for n in nodes})
    if sprites and sprites != ["aws"]:
        spec["sprite"] = sprites[0] if len(sprites) == 1 else sprites
    spec.update({"groups": groups, "nodes": nodes, "edges": edges})
    ids = [n["id"] for n in nodes] + [g["id"] for g in groups]
    for e in edges:
        for k in ("from", "to"):
            if e[k] not in ids:
                raise ValueError(f"{spec['id']}: edge endpoint {e[k]!r} undefined")
    return spec


def compile_file(path, confirm=()):
    blocks, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("@"):
            cur = [line]; blocks.append(cur)
        elif cur is not None:
            cur.append(line)
    out = []
    for b in blocks:
        spec = parse_block(b)
        dest = OUT / f"{spec['id']}.json"
        old = json.loads(dest.read_text(encoding="utf-8")) if dest.exists() else None
        spec = with_key_hash(spec, old, set(confirm))
        dest.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        out.append(spec["id"])
    return out


def main():
    if sys.argv[1:2] == ["--aliases"]:
        want = sys.argv[2] if len(sys.argv) > 2 else None
        tables = {"aws": ALIAS, "azure": AZ_ALIAS, "gcp": GCP_ALIAS, "generic": {g: "gen-" + g for g in sorted(GENERIC)}}
        for k, t in tables.items():
            if want in (None, k):
                print(f"[{k}]\n" + "\n".join(f"  {a:14} {v}" for a, v in sorted(t.items())))
        return
    args, confirm = sys.argv[1:], []
    if "--confirm" in args:
        i = args.index("--confirm")
        confirm = args[i + 1].split(",")
        del args[i:i + 2]
    files = [SRC / a for a in args] or sorted(SRC.glob("*.txt"))
    total = []
    for f in files:
        ids = compile_file(f, confirm)
        total += ids
        print(f"{f.name}: {len(ids)} specs")
    dup = {i for i in total if total.count(i) > 1}
    if dup:
        sys.exit(f"duplicate ids across sources: {sorted(dup)}")


if __name__ == "__main__":
    main()
