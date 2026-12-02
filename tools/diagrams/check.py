"""Verify every diagram before deploying.

    python3 tools/diagrams/check.py [--shots DIR] [--only Q000457,Q001025]

1. Consistency: the stored keyHash still matches the question's correct option text(s) (dsl.py); every service icon in a diagram must be named in the question's stem, correct
   option(s), explanation or services field. Nodes marked "implied" are listed for manual review.
   Every icon must be in its vendor sprite (assets/<aws|azure|gcp|generic>-icons.svg), the spec's
   "sprite" field must match its icons, and group types must exist in GROUP_STYLE (js/diagram.js).
2. Layout lint (real browser, same module the site uses): canvas overflow, overlapping labels,
   edge labels over icons or other edges, edges crossing icons, node labels or group titles,
   overlapping edges, edges hidden by their own label, icons straddling or labels spilling out of groups.
3. Screenshots of each rendered diagram (for visual review) when --shots is given.
Exit code 1 if any consistency or layout error is found.
"""
import argparse, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # Windows consoles default to cp949

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "tests"))   # testkit
from testkit import serve
sys.path.insert(0, str(ROOT / "tools" / "diagrams"))
from build_assets import SPRITES, sprite_of
from dsl import key_hash

# icon -> words that must appear in the question text. None = generic icon, no check.
ICON_TERMS = {
    "aws-users-48-light": None, "aws-user-48-light": None, "aws-client-48-light": None,
    "aws-mobile-client-48-light": None, "aws-generic-application-48-light": None,
    "aws-server-48-light": None, "aws-servers-48-light": None, "aws-internet-48-light": None,
    "amazon-vpc-customer-gateway": ["router", "customer gateway", "on-prem", "data center", "device"],
    "amazon-ec2": ["ec2", "instance", "server", "ami"], "amazon-ec2-auto-scaling": ["auto scaling", "scale", "capacity"],
    "amazon-cloudfront": ["cloudfront"], "aws-shield": ["shield"], "aws-waf": ["waf"],
    "amazon-simple-storage-service": ["s3"], "amazon-simple-queue-service": ["sqs", "queue"],
    "aws-lambda": ["lambda", "worker", "function"], "aws-direct-connect": ["direct connect", "dx"],
    "aws-direct-connect-gateway": ["dx gateway", "direct connect gateway"],
    "amazon-vpc-vpn-gateway": ["virtual private gateway", "vgw", "vpn gateway"],
    "amazon-route-53": ["route 53", "latency-based", "dns"], "amazon-dynamodb": ["dynamodb"],
    "aws-elastic-load-balancing-application-load-balancer": ["alb", "application load balancer", "load balanc"],
    "aws-elastic-load-balancing-network-load-balancer": ["nlb", "network load balancer"],
    "amazon-rds": ["rds"], "amazon-aurora": ["aurora"], "amazon-elasticache": ["elasticache", "cache"],
    "amazon-simple-notification-service": ["sns"], "amazon-eventbridge": ["eventbridge"],
    "amazon-api-gateway": ["api gateway"], "aws-transit-gateway": ["transit gateway"],
    "amazon-vpc-nat-gateway": ["nat"], "amazon-vpc-internet-gateway": ["internet gateway", "igw"],
    "amazon-efs": ["efs"], "amazon-kinesis-data-streams": ["kinesis"], "aws-global-accelerator": ["global accelerator"],
    "aws-key-management-service": ["kms"], "aws-secrets-manager": ["secrets manager"],
    "aws-organizations": ["organizations", "organization", "scp", "control tower"], "aws-backup": ["aws backup", "backup"],
    "aws-elastic-disaster-recovery": ["elastic disaster recovery", "drs"],
    "aws-database-migration-service": ["dms", "database migration"], "aws-privatelink": ["privatelink", "endpoint"],
    "aws-identity-and-access-management": ["iam", "role", "policy", "permission"],
    "aws-identity-access-management-aws-sts": ["sts", "assumerole", "temporary credential"],
    "amazon-cloudwatch": ["cloudwatch", "alarm", "monitor", "metric"],
    "aws-cloudformation": ["cloudformation", "iac", "infrastructure as code", "stackset", "template"],
    "amazon-ec2-auto-scaling": ["auto scaling", "scale", "capacity", "tier"],
    "amazon-virtual-private-cloud": ["vpc"], "aws-resource-access-manager": ["ram", "resource access manager", "share"],
    "aws-site-to-site-vpn": ["vpn"], "aws-directory-service-ad-connector": ["ad connector"],
    "aws-database-migration-service-database-migration-workflow-or-job": ["schema conversion", "sct", "convert the schema"],
    "aws-iam-identity-center": ["identity center", "single sign", "sso"], "aws-transit-gateway": ["transit gateway", "tgw"],
    "amazon-route-53-resolver": ["resolver"], "aws-snowball-edge": ["snowball"],
    "amazon-vpc-network-access-control-list": ["nacl", "network acl"], "amazon-vpc-peering-connection": ["peer"],
    "amazon-vpc-router": ["route"], "amazon-elastic-block-store-volume": ["ebs", "volume"], "amazon-vpc-endpoints": ["endpoint"],
    "aws-network-firewall-endpoints": ["firewall"], "aws-network-firewall": ["network firewall", "firewall"], "aws-firewall-48-light": None,
    "aws-systems-manager-session-manager": ["session manager"], "amazon-elastic-container-service": ["ecs", "task", "container"],
    "aws-fargate": ["fargate"], "amazon-q": ["amazon q", "q business"], "amazon-devops-guru": ["devops guru"], "amazon-bedrock": ["bedrock", "knowledge base", "agentcore", "guardrail", "model", "fm"],
    "amazon-textract": ["textract", "ocr"], "aws-outposts-family": ["outposts"], "aws-wavelength": ["wavelength"], "aws-lake-formation": ["lake formation"], "amazon-redshift": ["redshift"], "aws-glue-crawler": ["crawler"], "amazon-dynamodb-stream": ["stream"], "aws-glue-data-catalog": ["catalog", "metastore"],
    "amazon-managed-workflows-for-apache-airflow": ["airflow", "mwaa"], "amazon-sagemaker-ai": ["sagemaker"], "amazon-managed-streaming-for-apache-kafka": ["msk", "kafka"], "amazon-opensearch-service": ["opensearch"], "aws-health-dashboard": ["health"], "amazon-eventbridge-pipes": ["pipes"],
    "amazon-cloudwatch-synthetics": ["synthetics", "canary"], "amazon-ec2-image-builder": ["image builder"], "amazon-elastic-container-registry": ["ecr", "image"],
    "amazon-application-recovery-controller": ["recovery controller", "arc"], "aws-codeartifact": ["codeartifact"], "aws-appconfig": ["appconfig"],
    "aws-codebuild": ["codebuild", "build"], "aws-codepipeline": ["codepipeline", "pipeline"], "aws-systems-manager": ["systems manager", "ssm", "automation"], "aws-signer": ["signer", "sign"], "aws-cloudhsm": ["cloudhsm", "hsm"], "amazon-simple-storage-service-s3-object-lock": ["object lock"], "amazon-quicksight": ["quicksight", "quick sight", "amazon quick", "aws quick"], "aws-systems-manager-opscenter": ["opscenter", "opsitem"], "aws-systems-manager-automation": ["automation", "runbook"], "amazon-msk-amazon-msk-connect": ["msk connect"], "amazon-security-lake": ["security lake"], "aws-chatbot": ["chatbot", "slack"], "aws-control-tower": ["control tower"], "aws-config": ["config"], "amazon-vpc-lattice": ["lattice"], "aws-certificate-manager-certificate-authority": ["private ca", "certificate authority", "ca"], "aws-firewall-manager": ["firewall manager"], "amazon-data-firehose": ["firehose"],
    "aws-cloud-wan": ["cloud wan"], "amazon-vpc-flow-logs": ["flow log"], "aws-transit-gateway-attachment": ["attachment", "transit gateway"], "aws-organizations-account": ["account"], "aws-organizations-organizational-unit": ["ou", "organizational unit"],
    "aws-certificate-manager": ["acm", "certificate"], "aws-security-hub": ["security hub"], "aws-cloudtrail": ["cloudtrail"], "amazon-dynamodb-amazon-dynamodb-accelerator": ["dax"], "aws-step-functions": ["step functions"],
    "amazon-fsx-for-lustre": ["lustre"], "amazon-rds-proxy-instance": ["rds proxy"], "amazon-elastic-block-store": ["ebs"],
    "amazon-simple-storage-service-general-access-points": ["access point"], "aws-backup-backup-vault": ["backup"], "aws-backup-vault-lock": ["vault lock"], "aws-codedeploy": ["codedeploy"], "amazon-elasticache-elasticache-for-redis": ["redis", "elasticache"], "aws-elastic-load-balancing-gateway-load-balancer": ["gateway load balancer", "gwlb"],
}

# Azure / Google Cloud icons: overrides where the term built from the file name (see terms_for) is not how
# questions name the service. Generic icons (gen-*) are not checked: their label says what they stand for.
VENDOR_TERMS = {
    "az-virtual-networks": ["virtual network", "vnet"], "az-subnet": ["subnet"], "az-virtual-machine": ["vm", "virtual machine"],
    "az-vm-scale-sets": ["scale set", "vmss"], "az-network-interfaces": ["nic", "network interface"],
    "az-network-security-groups": ["nsg", "network security group"], "az-application-security-groups": ["application security group", "asg"],
    "az-firewalls": ["firewall"], "az-azure-firewall-policy": ["firewall polic"],
    "az-virtual-network-gateways": ["vpn gateway", "expressroute gateway", "virtual network gateway", "gateway"],
    "az-local-network-gateways": ["local network gateway", "on-premises", "head office"], "az-expressroute-circuits": ["expressroute"],
    "az-virtual-wans": ["virtual wan", "vwan"], "az-virtual-wan-hub": ["virtual hub", "virtual wan", "hub"],
    "az-load-balancers": ["load balancer"], "az-application-gateways": ["application gateway", "app gateway"],
    "az-web-application-firewall-policies-waf": ["waf", "web application firewall"], "az-front-door-and-cdn-profiles": ["front door"],
    "az-cdn-profiles": ["cdn"], "az-traffic-manager-profiles": ["traffic manager"], "az-private-endpoints": ["private endpoint", "private link"],
    "az-private-link": ["private link"], "az-private-link-service": ["private link service"], "az-dns-zones": ["dns"],
    "az-dns-private-resolver": ["private resolver", "dns resolver"], "az-bastions": ["bastion"], "az-nat": ["nat gateway", "nat"],
    "az-public-ip-addresses": ["public ip"], "az-route-tables": ["route table", "udr", "user-defined route"], "az-peerings": ["peer"],
    "az-virtual-router": ["route server"], "az-network-managers": ["virtual network manager"],
    "az-app-services": ["app service", "web app"], "az-app-service-plans": ["app service plan", "plan"], "az-function-apps": ["function"],
    "az-kubernetes-services": ["aks", "kubernetes"], "az-worker-container-app": ["container app"], "az-container-instances": ["container instance", "aci"],
    "az-container-registries": ["container registry", "acr", "registry"], "az-storage-accounts": ["storage"], "az-blob-block": ["blob"],
    "az-storage-container": ["container", "blob"], "az-storage-azure-files": ["azure files", "file share"], "az-storage-queue": ["queue"],
    "az-disks": ["disk"], "az-sql-database": ["sql database", "azure sql"], "az-sql-server": ["sql server", "logical server"],
    "az-sql-managed-instance": ["managed instance", "sql mi"], "az-azure-cosmos-db": ["cosmos"], "az-cache-redis": ["redis", "cache"],
    "az-event-hubs": ["event hub"], "az-event-grid-topics": ["event grid"], "az-system-topic": ["event grid", "system topic"],
    "az-azure-service-bus": ["service bus"], "az-logic-apps": ["logic app"], "az-api-management-services": ["api management", "apim"],
    "az-data-factories": ["data factory", "adf"], "az-azure-databricks": ["databricks"], "az-stream-analytics-jobs": ["stream analytics"],
    "az-key-vaults": ["key vault"], "az-managed-identities": ["managed identit"], "az-users": ["user"], "az-groups": ["group"],
    "az-log-analytics-workspaces": ["log analytics"], "az-application-insights": ["application insights", "app insights"],
    "az-microsoft-defender-for-cloud": ["defender for cloud"], "az-azure-sentinel": ["sentinel"], "az-policy": ["policy", "policies"],
    "az-management-groups": ["management group"], "az-subscriptions": ["subscription"], "az-resource-groups": ["resource group"],
    "az-backup-vault": ["backup vault", "backup"], "az-recovery-services-vaults": ["recovery services vault", "site recovery", "backup"],
    "az-azure-machine-learning": ["machine learning"], "az-cognitive-search": ["ai search", "cognitive search"],
    "az-on-premises-data-gateways": ["data gateway"],
    "gcp-virtual-private-cloud": ["vpc"], "gcp-compute-engine": ["compute engine", "vm", "instance"],
    "gcp-google-kubernetes-engine": ["gke", "kubernetes"], "gcp-cloud-load-balancing": ["load balanc"],
    "gcp-identity-aware-proxy": ["iap", "identity-aware proxy"], "gcp-identity-and-access-management": ["iam"],
    "gcp-cloud-storage": ["cloud storage", "bucket"], "gcp-cloud-interconnect": ["interconnect"], "gcp-partner-interconnect": ["partner interconnect"],
    "gcp-cloud-vpn": ["vpn"], "gcp-cloud-router": ["cloud router", "bgp"], "gcp-cloud-firewall-rules": ["firewall"],
    "gcp-access-context-manager": ["access context manager", "access level", "perimeter", "vpc service controls"],
    "gcp-cloud-apis": ["google api"], "gcp-pubsub": ["pub/sub", "pubsub"], "gcp-key-management-service": ["kms"],
    "gcp-vertexai": ["vertex", "agent platform"], "gcp-private-service-connect": ["private service connect", "psc"],
    "gcp-secret-manager": ["secret manager"], "gcp-security-command-center": ["security command center", "scc"],
    "gcp-cloud-sql": ["cloud sql"], "gcp-cloud-spanner": ["spanner"], "gcp-artifact-registry": ["artifact registry"],
    "gcp-apigee-api-platform": ["apigee"],
    "gcp-workload-identity-pool": ["workload identity"],"gcp-data-loss-prevention-api": ["sensitive data protection", "dlp"],
}
GENERIC_WORDS = {"profiles", "accounts", "account", "services", "service", "instances", "clusters", "api", "plans",
                 "namespaces", "jobs", "engine"}


def terms_for(icon):
    if icon in ICON_TERMS:
        return ICON_TERMS[icon]
    if icon in VENDOR_TERMS:
        return VENDOR_TERMS[icon]
    if icon.startswith("gen-"):
        return None
    if icon.startswith(("az-", "gcp-")):
        words = re.sub(r"^(az|gcp-u|gcp-cat|gcp)-", "", icon).split("-")
        words = words[1:] if words[0] in ("azure", "microsoft") and len(words) > 1 else words
        out = [" ".join(words)]
        if out[0].endswith("s"):
            out.append(out[0][:-1])
        short = [w for w in words if w not in GENERIC_WORDS]
        if short and short != words:
            out.append(" ".join(short))
        return out
    base = re.sub(r"^(amazon|aws)-", "", icon).replace("-", " ")
    return [base]


def sprite_symbols():
    out = {}
    for name, (path, _) in SPRITES.items():
        out[name] = set(re.findall(r'<symbol id="i-([^"]+)"', path.read_text(encoding="utf-8"))) if path.exists() else set()
    return out


def group_types():
    js = (ROOT / "js/diagram.js").read_text(encoding="utf-8")
    block = js[js.index("const GROUP_STYLE"):js.index("};", js.index("const GROUP_STYLE"))]
    return set(re.findall(r'"([\w-]+)":\s*\{', block))


def load_questions():
    qs = {}
    for f in (ROOT / "data").glob("*.json"):
        if not re.fullmatch(r"[A-Z]+(?:-[A-Z0-9]+)+\.json", f.name):
            continue
        exp = json.loads((ROOT / "data" / "explanations" / f.name).read_text(encoding="utf-8"))
        for q in json.loads(f.read_text(encoding="utf-8")):
            q["explanation"] = exp[q["id"]]
            qs[q["id"]] = q
    return qs


def consistency(ids):
    qs = load_questions()
    symbols, types = sprite_symbols(), group_types()
    errors, implied = [], []
    for qid in ids:
        spec = json.loads((ROOT / "diagrams" / f"{qid}.json").read_text(encoding="utf-8"))
        q = qs.get(qid)
        if not q:
            errors.append(f"{qid}: question not found in data/")
            continue
        for g in spec.get("groups", []):
            if g["type"] not in types:
                errors.append(f"{qid}: group {g['id']} has unknown type {g['type']!r} (not in GROUP_STYLE)")
        need = {sprite_of(n["icon"]) for n in spec.get("nodes", [])}
        declared = spec.get("sprite", "aws")
        declared = {declared} if isinstance(declared, str) else set(declared)
        if need and need != declared:
            errors.append(f"{qid}: \"sprite\" {sorted(declared)} does not match its icons {sorted(need)}")
        for n in spec.get("nodes", []):
            if n["icon"] not in symbols[sprite_of(n["icon"])]:
                errors.append(f"{qid}: icon {n['icon']} missing from {SPRITES[sprite_of(n['icon'])][0].name} (run build_assets.py)")
        keyed = [c["text"] for c in q["choices"] if c["key"] in q["correctKeys"]]
        if spec.get("keyHash") != key_hash(keyed):
            errors.append(f"{qid}: " + ("no keyHash (recompile with tools/diagrams/dsl.py)" if "keyHash" not in spec else
                          "the correct option text changed since this diagram was drawn: redraw it or re-confirm that it "
                          f"still fits, then recompile (python3 tools/diagrams/dsl.py --confirm {qid})"))
        correct = " ".join(keyed)
        text = " ".join([q["stem"], correct, q["explanation"], " ".join(q.get("services", []))]).lower()
        for n in spec.get("nodes", []):
            if n.get("implied"):
                implied.append(f"{qid}: {n['label']!r} — {n['implied']}")
                continue
            t = terms_for(n["icon"])
            if t and not any(w in text for w in t):
                errors.append(f"{qid}: node {n['id']} ({n['icon']}) not mentioned in question/explanation")
    return errors, implied


def layout(ids, shots):
    from playwright.sync_api import sync_playwright
    srv, base = serve(ROOT)
    url = f"{base}tools/diagrams/preview.html?only={','.join(ids)}"
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 560, "height": 900}, device_scale_factor=2)
        page.route("**/fonts.googleapis.com/**", lambda r: r.abort())
        page.goto(url)
        page.wait_for_function("window.__lint !== undefined", timeout=60000)
        res = page.evaluate("window.__lint")
        if shots:
            out = pathlib.Path(shots); out.mkdir(parents=True, exist_ok=True)
            for qid in ids:
                fig = page.locator(f"#item-{qid} figure")
                if fig.count():
                    fig.screenshot(path=str(out / f"{qid}.png"))
        b.close()
    srv.shutdown()
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots")
    ap.add_argument("--only")
    a = ap.parse_args()
    ids = a.only.split(",") if a.only else json.loads((ROOT / "diagrams/index.json").read_text(encoding="utf-8"))["ids"]
    errors, implied = consistency(ids)
    lint = layout(ids, a.shots)
    for qid, issues in lint.items():
        errors += [f"{qid}: {i}" for i in issues]
    print(f"checked {len(ids)} diagrams")
    if implied:
        print("implied nodes (review manually):\n  " + "\n  ".join(implied))
    if errors:
        print("ERRORS:\n  " + "\n  ".join(errors))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
