# Google Cloud exams — facts and writing rules

Read this before any `GCP-*` work. Facts come from the exam page (cloud.google.com/learn/certification/...), the
exam guide PDF it links (services.google.com/fh/files/misc/...) and the product docs on docs.cloud.google.com only.
Read docs with `python3 tools/learn_fetch.py --grep "<terms>" <url>` (shared cache).

## Exams

### GCP-ACE Associate Cloud Engineer (added 2026-10-30)
Sources: https://cloud.google.com/learn/certification/cloud-engineer and the standard exam guide
https://services.google.com/fh/files/misc/associate_cloud_engineer_exam_guide_english.pdf (read 2026-10-30). The exam
page says: "This exam was updated to reflect recent branding changes. Refer to the exam guide to review product names
used on the exam."

| Item | Value |
|---|---|
| Length | 2 hours |
| Questions | "50-60 multiple choice and multiple select questions". This bank assumes 55 (mock length only) |
| Pass mark | Not published (pass/fail). `exam-specs.json` has `passMarkUnpublished: true`; the mock uses the 80% target |
| Domains | D1 setting up a cloud solution environment ~20%, D2 planning and implementing ~30%, D3 ensuring successful operation ~30%, D4 configuring access and security ~20% |
| Prerequisites | None; 6+ months hands-on recommended |

### GCP-PCA Professional Cloud Architect (added 2026-10-31)
Sources: https://cloud.google.com/learn/certification/cloud-architect and the standard exam guide
https://services.google.com/fh/files/misc/professional_cloud_architect_exam_guide_english.pdf (read 2026-10-31); the four
case studies (v6.1) are linked from it: `.../v6.1_pca_{altostrat_media,cymbal_retail,ehr_healthcare,knightmotives_automotive}_case_study_english.pdf`.
The exam page says it "was updated to reflect recent branding changes. Refer to the exam guide to review product names".

| Item | Value |
|---|---|
| Length | 2 hours |
| Questions | "50-60 multiple choice and multiple select questions". This bank assumes 55 (mock length only) |
| Pass mark | Not published. `passMarkUnpublished: true` |
| Case studies | 2 per exam, 20-30% of the questions, 4 published (digest: `tools/qgen/GCP-PCA-cases.md`) |
| Sections | D1 design and plan ~25%, D2 manage and provision ~17.5%, D3 security and compliance ~17.5%, D4 analyze and optimize processes ~15%, D5 managing implementation ~12.5%, D6 solution and operations excellence ~12.5% |
| Tasks | 22: 1.1-1.5, 2.1-2.5, 3.1-3.2, 4.1-4.2, 5.1-5.2, 6.1-6.6 (`data/exam-tasks.json`) |
| Prerequisites | None; 3+ years industry, 1+ year designing on Google Cloud recommended. Cert valid 2 years |

Writing rules (in addition to the shared ones below):
- Professional depth: design decisions and trade-offs against business and technical requirements (availability, cost, latency,
  compliance, migration effort), not command syntax. No console click paths, no prices, limits or quotas.
- About 25% of questions build on one of the four case studies: the stem names the business and gives the one or two facts the
  decision needs, in own words (digest only; never copy the case text). Spread the cases; one case per question.
- Well-Architected Framework pillars (operational excellence, security, reliability, performance optimization, cost
  optimization, sustainability) frame the answers; use the guide's names: Gemini Enterprise Agent Platform / Agent Platform,
  Gemini Cloud Assist, Model Armor, Chrome Enterprise Premium, Migration Center, Cloud Run functions.
- Gemini Cloud Assist is named in the exam guide but its product page labels the investigations tool, proactive investigations and cost-anomaly monitoring "private preview" (docs overview: no label; checked 2026-10-31): the PCA bank keeps them and says so in G: (Q009002, Q009003, Q009038, e01); other previews stay out.
- Preview or deprecated features stay out of keys (Deployment Manager ended 2026-03-31; Infrastructure Manager or Terraform instead).
- Overlap: GCP-ACE (hands-on) and GCP-CDL / GCP-GAIL share product facts; read their published questions first, test the
  architect's choice (which design and why), not the console step.

### GCP-PAA Professional Agentic Architect (added 2026-12-02, owner approved)
Sources: https://cloud.google.com/learn/certification/agentic-architect/ and the exam guide
https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf (both read 2026-12-02); product
facts on docs.cloud.google.com only. Batch plan: `batches/GCP-PAA/PLAN.md`.

| Item | Value |
|---|---|
| Length | 2 hours |
| Questions | "50-60 multiple choice questions" (page). This bank assumes 55 (mock length only) and uses about 15-20% "(Select TWO)" like the other Google banks |
| Pass mark | Not published. `passMarkUnpublished: true` |
| Fee, languages, delivery | $200; English, Japanese; online- or onsite-proctored (Pearson) |
| Two parts | Part 1 proctored multiple-choice exam; part 2 (after a pass) "PAA hands-on labs in Google Skills" via CM Connect. This bank covers part 1 only |
| Sections | D1 building agents using low-code tools ~13%, D2 using coding agents for application development ~17%, D3 developing custom agents ~33%, D4 evaluating and deploying agentic workflows ~22%, D5 securing and governing agentic workflows ~15% |
| Tasks | 11: 1.1-1.2, 2.1-2.2, 3.1-3.3, 4.1-4.2, 5.1-5.2 (`data/exam-tasks.json`) |
| Prerequisites | None; 3+ years building, testing, deploying and managing cloud solutions incl. 1+ year building agentic solutions on Google Cloud. Validity 1 year (not 2) |

Names (use the guide's in stems and options; checked against docs.cloud.google.com 2026-12-02):
- Guide's in-scope tool list: Agent Development Kit (ADK), Agent Gateway, Agent Identity, Agent Registry, Agent Retrieval and Vector
  Search, Agent Runtime (formerly Agent Engine), Agent Search (formerly Vertex AI Search), agentic protocols (Agent2Agent [A2A], MCP),
  Agents CLI in Agent Platform, Antigravity (CLI, SDK, App), BigQuery, Cloud Run, Cloud SQL, Cloud Storage, Firestore, Gemini
  Enterprise, Gemini LLMs, Gen AI evaluation service, Google Cloud Observability (Cloud Logging and Cloud Trace), GKE, Memorystore for
  Redis, Model Armor, Model Context Protocol (MCP) servers, Model Garden, RAG Engine, Sensitive Data Protection, Skill Registry,
  Workflow Builder (formerly Agent Designer). The bullets also name Gemini Enterprise Workflow Builder, Customer Experience Agent Studio
  (CX Agent Studio), Agent Platform Memory Bank, "managed sessions" (docs: Agent Platform Sessions), Agent Platform Gen AI evaluation
  service, ADK evaluation tooling (evalset), custom autoraters, Google Cloud MCP servers, Principal Access Boundary (PAB),
  human-in-the-loop (HITL), Cloud Workstations, "Claude Code on Google Cloud".
- Docs names that differ: Agent Retrieval is "formerly Vector Search 2.0" (Vector Search 1.0 stays "Vector Search"); the docs rename
  table lists "Gen AI evaluation service on Vertex AI -> Gen AI evals" while the overview page is still titled "Gen AI evaluation
  service"; keep the guide's name. Never write Vertex AI, Agent Builder, Agent Engine, Agentspace or Dialogflow CX in options (G: may
  say "Agent Runtime (formerly Agent Engine)" once).
- Not in the guide: Agent Garden (Preview), Agent Studio, Managed Agents API (Preview), CodeMender (Preview). Distractors only, never keys.
- Agent Platform overview (docs) groups the platform as Build / Scale / Govern / Optimize; Agent Gateway "together with Model Armor"
  enforces runtime policies; Agent Registry catalogs agents, tools and MCP servers; Agent Identity is "a fully managed, unique identity
  for each agent" (SPIFFE-based, x509 certificate); Agent Gateway checks Agent Registry destinations and IAM Unified Access Policies
  ("all connections are blocked unless an explicit IAM policy grants access").

Launch stages (docs.cloud.google.com page banners, nav labels and Agent Platform release notes, checked 2026-12-02). GA, may be keyed:
Agent Runtime, Agent Platform Sessions, Memory Bank (incl. memory profiles, IngestEvents), Agent Identity (GA at the platform launch),
Agent Registry (agents and MCP servers), Agent Gateway for Agent Runtime and Gemini Enterprise (GA 2026-06-18) incl. Model Armor on a
gateway, IAM Unified Access Policies (GA 2026-08-31), RAG Engine (GA; some regions allowlist), Vector Search, Agent Retrieval
(overview has no banner), Gen AI evaluation service and agent evaluation (no banner), Google Cloud MCP servers overview, Model Armor,
Principal Access Boundary policies (cover agent identities), Workflow Builder and CX Agent Studio overviews (no banner).
Preview or Limited Preview, keep out of keys (a G: line may name the stage when a distractor depends on it):
- Skill Registry (whole product, "public preview"); Agent Registry standalone skills / "Register skills"; "Governing Agent Skills".
- A2A hosting and registration: "Create an Agent2Agent agent" and "Use an A2A agent" on Agent Runtime, "Register and manage A2A agents"
  in Gemini Enterprise. The A2A protocol itself (agent cards, task delegation between agents) is fair to key; the managed A2A
  features are not.
- Agent Gateway for GKE (Preview 2026-11-12), for Cloud Run (Limited Preview), for cross-cloud (Limited Preview); Cloud Trace
  integration with Agent Gateway (Preview); token management policies and extension bindings ("coming soon").
- Semantic governance policies (Preview) and their metrics; Agent Anomaly Detection; Monitor content security.
- Agent Identity API `agentidentity.googleapis.com` (Preview, replaces IAM Connectors API), "Create and deploy an agent with Agent CLI and
  Agent Identity" (Preview), agent access to sandboxes; auth manager 3-legged OAuth / API key (`iam/docs/auth-with-3lo`) and
  "Authenticate MCP servers with 3LO" (Preview). Key OAuth 2.0 as the pattern, not these preview features.
- Agent Retrieval remote MCP server, SearchDocuments API, RAG Engine with Vector Search 2.0, RAG metadata search, Feature Store with
  RAG, RAG in Live API, Vector Search import from BigQuery.
- Agent Runtime revisions and traffic management, LlamaIndex template; Example Store; feedback service; Agent Garden; Managed Agents
  API; CodeMender; Gemini Enterprise connectors for Knowledge Catalog, Google Groups and Notebook; CX Agent Studio Google Maps tools.
- Model names and versions (any `-preview` model), prices, quotas and limits (e.g. 5,000 registry resources per gateway) never keyed.

Sources gap (2026-12-02): Antigravity skills/plugins/hooks/rules/subagents (guide 2.2), Agents CLI "agent vs human mode" (3.1), ADK
internals and evalset files (adk.dev / google.github.io/adk-docs), the A2A and MCP specifications (a2a-protocol.org,
modelcontextprotocol.io) are documented outside docs.cloud.google.com, and those hosts are blocked by the network policy here.
Until the owner allows them, write those questions only from what docs.cloud.google.com states (Agents CLI quickstart: setup with
`uvx`, the `google-agents-cli-*` skills for scaffold, ADK code, eval and deploy; AI developer tools overview: Antigravity app, CLI and
IDE extensions, enterprise gateway) and keep to concepts, not file names or flags.

Writing rules (in addition to the shared ones below):
- Professional depth: the architect's design choice and its trade-off (reliability, latency, cost, security, scalability, effort),
  not console clicks, CLI flags or SDK signatures. Short ADK code fragments only when the docs show the same construct.
- Every question names a concrete scenario (team, data, agents, tools) and the requirement that decides; agent behaviour claims
  (memory, sessions, retrieval, evaluation metrics) must match the docs page cited in `# src:`.
- Overlap: GCP-GAIL (business view of Agent Platform, Gemini Enterprise, Model Armor), GCP-PCA T2.4/T2.5 and GCP-PSE T3.3 (AI
  security) already exist: grep them first and test the agent architect's build/evaluate/govern decision instead.
- Hot spots, one batch each (others use them only as distractors): CX Agent Studio flows/pages/routes b01; multimodal ingestion b02;
  Antigravity skills/rules/subagents and Agents CLI b03; Sessions and Memory Bank b04; RAG, embeddings, reranking b05; A2A vs MCP
  and multi-agent patterns b06; golden datasets and evalsets b07; runtime choice (Agent Runtime vs Cloud Run vs GKE) b08; Principal
  Access Boundary and OAuth 2.0 for tools b09; Agent Gateway, Model Armor and HITL b10.

### GCP-PDE Professional Data Engineer (added 2026-11-06)
Sources: https://cloud.google.com/learn/certification/data-engineer (read 2026-11-06) and the exam guide
https://services.google.com/fh/files/misc/professional_data_engineer_exam_guide_english.pdf; product facts on docs.cloud.google.com only.

| Item | Value |
|---|---|
| Length | 2 hours |
| Questions | "40-50 multiple choice and multiple select questions". This bank assumes 45 (mock length only) |
| Pass mark | Not published. `passMarkUnpublished: true` |
| Sections | D1 designing data processing systems ~22%, D2 ingesting and processing the data ~25%, D3 storing the data ~20%, D4 preparing and using data for analysis ~15%, D5 maintaining and automating data workloads ~18% |
| Tasks | 19: 1.1-1.4, 2.1-2.3, 3.1-3.4, 4.1-4.3, 5.1-5.5 (`data/exam-tasks.json`) |
| Prerequisites | None; 3+ years industry, 1+ year designing and managing solutions on Google Cloud recommended. Cert valid 2 years |

Writing rules (in addition to the shared ones below):
- Professional depth: pick the data design or service that fits business and technical requirements (latency, volume, cost,
  governance, residency, operational effort), not command syntax. No console click paths, no prices, limits or quotas.
- Use the guide's product names (Dataflow, Apache Beam, Dataproc, Cloud Data Fusion, Dataform, BigQuery, BigLake, BigQuery
  Editions and reservations, BI Engine, Analytics Hub, Dataplex / Dataplex Catalog, Cloud Composer, Workflows, Datastream,
  Database Migration Service, BigQuery Data Transfer Service, Transfer Appliance, Cloud DLP / Sensitive Data Protection,
  BigQuery ML). Check each name on docs.cloud.google.com before keying: products get renamed (the ACE and PCA banks hit several).
- Preview, beta and deprecated features stay out of keys; say so in G if a distractor depends on one.
- Renames seen on docs (2026-11-13, guide fact-check): Conversational Insights -> "Customer Experience Insights"; Customer Engagement Suite -> "Gemini Enterprise for Customer Experience"; Conversational Agents page title "CX Agent Studio"; Vertex AI Search -> "Agent Search"; Vertex AI -> "Gemini Enterprise Agent Platform" ("an evolution of Vertex AI"). Exam guides keep the old names.
- Renames seen on docs (2026-11-06): Dataplex Universal Catalog is now "Knowledge Catalog" (2026-04-10; API, CLI, IAM names unchanged);
  Analytics Hub is "BigQuery sharing"; Dataproc is "Managed Service for Apache Spark"; Cloud Composer is "Managed Service for Apache
  Airflow"; Vertex AI is "Agent Platform". Keys and options use the exam guide's names; the new name appears only in G.
- Overlap: GCP-PCA and GCP-ACE already cover generic storage, IAM and networking; read their published questions first and test
  the data engineer's choice (which pipeline, store, model or governance design and why).
- Streaming facts (windowing, triggers, watermarks, late data, exactly-once) belong to ONE batch (b03); BigQuery capacity and
  reservations to b08; Dataplex and governance to b06.

### GCP-PSE Professional Cloud Security Engineer (added 2026-11-06)
Sources: https://cloud.google.com/learn/certification/cloud-security-engineer (read 2026-11-06) and the exam guide
https://services.google.com/fh/files/misc/professional_cloud_security_engineer_exam_guide_english.pdf; product facts on docs.cloud.google.com only.

| Item | Value |
|---|---|
| Length | 2 hours |
| Questions | "50-60 multiple choice questions" (the page says multiple choice only). This bank assumes 55 (mock length only) and still uses about 15-20% "(Select TWO)" as the other Google banks do: re-check when the page changes |
| Pass mark | Not published. `passMarkUnpublished: true` |
| Sections | D1 configuring access ~25%, D2 securing communications and boundary protection ~22%, D3 ensuring data protection ~23%, D4 managing operations ~19%, D5 supporting compliance requirements ~11% |
| Tasks | 14: 1.1-1.5, 2.1-2.3, 3.1-3.3, 4.1-4.2, 5.1 (`data/exam-tasks.json`) |
| Prerequisites | None; 3+ years industry, 1+ year designing and managing solutions on Google Cloud recommended. Cert valid 2 years |

Writing rules (in addition to the shared ones below):
- Professional depth: the security design or control that fits the threat and requirement, with its trade-off (blast radius, operational effort, auditability), not command syntax or console paths. No prices, limits or quotas.
- Use the guide's names (Cloud Identity, Workforce Identity Federation, Workload Identity Federation, Privileged Access Manager, Access Context Manager, Policy Intelligence, Cloud NGFW, Cloud Armor, Secure Web Proxy, VPC Service Controls, Sensitive Data Protection, Secret Manager, Cloud KMS / EKM, Confidential Computing, Binary Authorization, Security Command Center, Assured Workloads, Access Transparency, Access Approval, "Gemini Enterprise Agent Platform"). Check each on docs.cloud.google.com before keying: renames are frequent.
- Preview, beta and deprecated features stay out of keys (several SCC, Model Armor and AI security features are Preview: check each).
- Overlap: GCP-PCA D3 (security and compliance), GCP-ACE D4 (access and security) and GCP-PDE b01/b06 (CMEK, Sensitive Data Protection, policy tags, masking) already exist; grep them first and test the security engineer's choice at a deeper level (which control, scoped how, and why not the alternatives).
- Hot spots, one batch each: Workload Identity Federation b01; IAM conditions/deny and Privileged Access Manager b02; Cloud Armor and Cloud NGFW layer 7 b03; VPC Service Controls b04; EKM and key import/rotation b06; Confidential Computing and AI security b07; Binary Authorization b08; Security Command Center and log sinks b09; Assured Workloads, Access Transparency and Access Approval b10.

### GCP-GAIL Generative AI Leader (added 2026-10-30)
Sources: https://cloud.google.com/learn/certification/generative-ai-leader and the exam guide
https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf (read 2026-10-30; the exam page
says "This exam was recently updated to reflect branding changes. Refer to the exam guide to review product names").

| Item | Value |
|---|---|
| Length | 90 minutes |
| Questions | "50-60 multiple choice questions". This bank assumes 55 (mock length only) |
| Pass mark | Not published (pass/fail). `passMarkUnpublished: true` |
| Domains | D1 fundamentals of gen AI ~30%, D2 Google Cloud's gen AI offerings ~35%, D3 techniques to improve model output ~20%, D4 business strategies ~15% |
| Prerequisites | None. Business-level: strategy and influence, "not technical implementation" |

### GCP-CDL Cloud Digital Leader (added 2026-10-30)
Sources: https://cloud.google.com/learn/certification/cloud-digital-leader and the exam guide
https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf ("launched on August 12, 2026"; the
exam page says "As of August 12, the new version of the exam is now live").

| Item | Value |
|---|---|
| Length | 90 minutes |
| Questions | "50-60 multiple choice and multiple select questions". This bank assumes 55 (mock length only) |
| Pass mark | Not published (pass/fail). `passMarkUnpublished: true` |
| Domains | D1 digital transformation ~18%, D2 data transformation ~18%, D3 AI ~18%, D4 modernize infrastructure and applications ~18%, D5 trust and security ~18%, D6 scaling with operations ~10% |
| Prerequisites | None; "experience collaborating with technical professionals" recommended |

## Codes and task ids
- Google Cloud exams have no codes: this bank uses `GCP-` + an abbreviation. Vendor `gcp`, tab "Google Cloud".
- `GCP-ACE` (Associate Cloud Engineer), level `associate`; tasks T1.1-T4.2 are the guide's 12 numbered sections
  (1.1, 1.2, 2.1-2.4, 3.1-3.4, 4.1, 4.2), recorded in `tools/qgen/tasks.json` (Korean) and `data/exam-tasks.json`.

- `GCP-PAA` (Professional Agentic Architect), level `professional`; tasks T1.1-T5.2 are the guide's 11 numbered sections (1.1, 1.2,
  2.1, 2.2, 3.1-3.3, 4.1, 4.2, 5.1, 5.2), in `tools/qgen/tasks.json` (Korean) and `data/exam-tasks.json`.

- `GCP-GAIL` (Generative AI Leader), level `foundational`; tasks T1.1-T4.3 are the guide's 15 numbered sections (1.1-1.4,
  2.1-2.5, 3.1-3.3, 4.1-4.3), in `tools/qgen/tasks.json` (Korean) and `data/exam-tasks.json`. The guide repeats the
  data bullets of 1.1 under 1.2: questions about data types and quality go to T1.2.

- `GCP-CDL` (Cloud Digital Leader), level `foundational`; tasks T1.1-T6.2 are the guide's 14 numbered sections (1.1, 1.2,
  2.1-2.3, 3.1, 3.2, 4.1-4.3, 5.1, 5.2, 6.1, 6.2), in `tools/qgen/tasks.json` (Korean) and `data/exam-tasks.json`.

## Writing rules
- Use the product names of the current exam guide: Cloud Run functions (not Cloud Functions), Google Cloud
  Observability (Cloud Monitoring, Cloud Logging), Cloud Next Generation Firewall (Cloud NGFW) policies, Google Cloud
  Hyperdisk, Gemini Enterprise Agent Platform (formerly Vertex AI; Agent Runtime formerly Vertex AI Agent Engine,
  Workbench formerly Vertex AI Workbench), Gemini Cloud Assist, Google Cloud Managed Service for Apache Kafka /
  Prometheus. When docs still show an old name, use the guide's name and mention the old one once in G: if helpful.
- ACE is hands-on: scenarios about a small team running projects. `gcloud`, `gsutil`/`gcloud storage`, `kubectl` and
  `bq` commands are fine when each flag is checked on docs.cloud.google.com; keep snippets short and test what a
  command does, not memorised flag trivia the docs don't show. Prefer `gcloud storage` over `gsutil` (docs call
  gsutil legacy).
- No prices or free-tier numbers. "Estimating costs" questions use the Pricing Calculator, storage classes'
  minimum storage durations and retrieval fees as concepts, never dollar amounts.
- Nothing in preview is keyed; check the docs' "Preview" banner. Retired products are never the right answer:
  Container Registry shut down 2025-03-18 (use Artifact Registry); Cloud Deployment Manager reached end of support
  2026-03-31 (use Infrastructure Manager or Terraform).
- Cloud Storage has five storage classes: Standard, Nearline, Coldline, Archive and Rapid (zonal buckets only); never
  write "all classes" when only the four location-flexible ones are meant.
- IAM: the basic roles are now Admin, Writer and Reader (`roles/admin`, `roles/writer`, `roles/reader`); Owner, Editor
  and Viewer are "legacy basic roles" (no IAM Conditions). Basic roles of either set are discouraged in production;
  prefer predefined roles; custom roles exist at
  organization or project level (not folder). Verify each role name (`roles/...`) on the docs before keying it.
- Write in the detailed style of CLAUDE.md (G/W/X/T) and list the docs pages relied on as `# src:` lines.
- GCP-GAIL is a business-level exam: stems are about choosing the right product, approach or practice for a business
  need, never commands, code or console steps. Product names follow the guide: Gemini Enterprise Agent Platform
  ("Agent Platform", formerly Vertex AI), Agent Search, Conversational Agents, Gemini Enterprise, Gemini for Google
  Workspace, Model Garden, Agent Studio, Google AI Studio, Secure AI Framework (SAIF). When docs still show an old
  name (Vertex AI, Dialogflow, Agentspace), use the guide's name and mention the old one once in G: if helpful.
- Gen AI products change fast: nothing in preview, no model version numbers, context-window sizes, prices, limits,
  regions or plan names in keyed answers. Test the capability and the reason to choose it.
- Unreachable hosts (network policy): workspace.google.com, ai.google.dev, deepmind.google, saif.google,
  support.google.com. Gemini for Workspace, Gemma, Imagen, Veo and SAIF facts come from cloud.google.com and
  docs.cloud.google.com pages (products/gemini-for-workspace, Model Garden and generative-ai model pages,
  transform/secure-ai-framework); claims those pages do not settle are left out.
- Since 2026-12-01 (owner approved) support.google.com is an allowed fact source for the Gemini app and Gems: Gemini Apps
  Help (`/gemini/`) and Workspace Admin Help (`/a/`). Proxy check 2026-12-01: `/gemini/`, `/mail/`, `/docs/` load; `/a/` still 403.
- GCP-CDL is a business-level exam like GCP-GAIL: stems describe a business goal and ask which approach, product or
  benefit fits; no commands, flags or console steps. Use the guide's current names (Managed Service for Apache Spark,
  Gemini Enterprise Agent Platform / Agent Platform, Google Security Operations, Google Threat Intelligence, AI
  Protection, Model Armor, Cloud Run functions). Same rules as GCP-GAIL: nothing preview or deprecated keyed, no prices,
  limits, plan or tier names, no model versions. Product facts overlap GCP-ACE (hierarchy, storage classes, IAM) and
  GCP-GAIL (AI, security tools): test the business value and the reason to choose, not the configuration, and read
  `data/GCP-ACE.json` / `data/GCP-GAIL.json` questions before writing so scenarios are not repeated.

- 2026-04-20: BigLake is documented as "Lakehouse", BigLake metastore as "Lakehouse runtime catalog" (options may keep BigLake; G: names both).
