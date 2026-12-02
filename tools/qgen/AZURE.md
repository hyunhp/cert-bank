# Microsoft Azure question rules (AZ-*, AI-*, SC-*)

Read this before writing, reviewing or fixing any `AZ-*`, `AI-*` or `SC-*` batch. It records what the official pages say
(checked 2026-10-29) and the rules this bank adds on top. Every fact must be checkable on
learn.microsoft.com (the only Microsoft host allowed in this environment).

## Official facts the site mirrors
Sources: study guide https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900
("Skills measured as of July 20, 2026", page updated 2026-06-22) and the certification page
https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/.

| Item | Value |
|---|---|
| Exam | AZ-900 Microsoft Azure Fundamentals |
| Length | 45 minutes ("You will have 45 minutes to complete this assessment") |
| Questions | Not published. This bank assumes 45 (`questions` in `exam-specs.json`), used only for mock length |
| Pass mark | Scaled score 700 or greater (`passingScore`) |
| Domains | D1 Describe cloud concepts 25-30%, D2 Describe Azure architecture and services 35-40%, D3 Describe Azure management and governance 30-35%. Ranges are published; `exam-specs.json` stores the midpoints (27.5 / 37.5 / 32.5) |
| Question types | The real exam also uses yes/no series, drag-and-drop and hotspot items. This bank only has single- and multi-answer multiple choice; turn those skills into normal scenario questions |
| Preview features | "Most questions cover features that are general availability (GA)": key answers must be GA features |

### AZ-104 Microsoft Azure Administrator (added 2026-10-29)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-104 ("Skills measured as
of April 17, 2026", page updated 2026-03-19) and https://learn.microsoft.com/en-us/credentials/certifications/azure-administrator/.

| Item | Value |
|---|---|
| Length | 100 minutes ("You will have 100 minutes to complete this assessment") |
| Questions | Not published. This bank assumes 50 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 identities and governance 20-25%, D2 storage 15-20%, D3 compute 20-25%, D4 virtual networking 15-20%, D5 monitor and maintain 10-15%; `exam-specs.json` stores the midpoints |
| Item types | The real exam may include interactive components (labs, case studies); this bank only has multiple choice |

### AI-901 Microsoft Azure AI Fundamentals (added 2026-10-29)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901 ("Skills measured as
of April 15, 2026", page updated 2026-07-13) and https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-fundamentals/
("The English language version of this certification was updated on April 15, 2026"). AI-901 replaces AI-900 (retired
2026-06-30).

| Item | Value |
|---|---|
| Length | Not on the exam page; Learn's exam-duration page gives Fundamentals exams 45 minutes |
| Questions | Not published. This bank assumes 45 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 Identify AI concepts and capabilities 40-45%, D2 Implement AI solutions by using Microsoft Foundry 55-60%; `exam-specs.json` stores the midpoints |
| Audience | Beginning AI developers: conceptual AI knowledge plus basic Python and familiarity with Azure resources |
| Preview features | "Most questions cover features that are general availability (GA). The exam may contain questions on Preview features if those features are commonly used." Key answers stay on GA features; when a feature is preview, say so in the explanation |

### AI-103 Developing AI Apps and Agents on Azure (added 2026-10-30)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103 ("Skills measured as
of April 16, 2026") and https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/
(Microsoft Certified: Azure AI Apps and Agents Developer Associate). AI-103 replaces AI-102 (retired 2026-06-30).

| Item | Value |
|---|---|
| Length | 120 minutes ("You will have 120 minutes to complete this assessment") |
| Questions | Not published. This bank assumes 50 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 Plan and manage an Azure AI solution 25-30%, D2 Implement generative AI and agentic solutions 30-35%, D3 computer vision 10-15%, D4 text analysis 10-15%, D5 information extraction 10-15%; `exam-specs.json` stores the midpoints |
| Item types | "You may have interactive components"; this bank only has multiple choice |
| Preview features | Same note as AI-901: mostly GA, commonly used preview features possible. Key answers stay on GA features |

### AI-200 Developing AI Cloud Solutions on Azure (added 2026-12-02)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-200 (page updated
2026-11-30, metadata ms.date 2026-04-15, footer "Last updated on 2026-10-30"; the guide has NO "Skills measured as of"
heading and no change table, so this bank records "skills as of 2026-04-15 (ms.date; no dated heading)", owner
2026-12-02) and https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-cloud-developer-associate/
(Microsoft Certified: Azure AI Cloud Developer Associate, "Last Updated 10/07/2026"). All checked 2026-12-02.

| Item | Value |
|---|---|
| Length | 120 minutes ("You will have 120 minutes to complete this assessment") |
| Questions | Not published. This bank assumes 50 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 Develop containerized solutions on Azure 20-25%, D2 Develop AI solutions by using Azure data management services 25-30%, D3 Connect to and consume Azure services 20-25%, D4 Secure, monitor, and troubleshoot Azure solutions 20-25%; `exam-specs.json` stores the midpoints (22.5 / 27.5 / 22.5 / 22.5, sum 95, unnormalized like AZ-104). D4 name = the skills-outline heading; "Skills at a glance" and the certification page say "Secure, monitor, troubleshoot Azure solutions" |
| Item types | "You may have interactive components"; this bank only has multiple choice |
| Preview features | Same note as AI-901: mostly GA, commonly used preview features possible. Key answers stay on GA features |
| Languages | English, Arabic (Saudi Arabia), Chinese (Simplified), Chinese (Traditional), French, German, Indonesian (Indonesia), Italian, Japanese, Korean, Portuguese (Brazil), Russian, Spanish |
| Audience | Back-end AI developer: Azure and third-party SDKs, data services, messaging and eventing, vector databases, **Python**, containers, monitoring |
| Predecessor | AZ-204 Developing Solutions for Microsoft Azure: exam retired 2026-07-31 (its Learn study guide). The AI-200 guide's "Get trained" link still points to the az-204 exam page. AZ-204 is not in this bank, so nothing is shared |

AI-200 status facts (checked on Learn 2026-12-02; re-check a fact older than a few months before keying it):
- GA (no preview label found), fine to key: Cosmos DB for NoSQL vector search (vector policy, `flat` / `quantizedFlat` /
  `diskANN` index types, `VectorDistance`), change feed latest-version mode, pgvector (HNSW, IVFFlat) and the DiskANN index
  (`pg_diskann`) on Azure Database for PostgreSQL, Azure Managed Redis vector search (RediSearch module), Event Grid
  namespaces, App Configuration, App Service sidecars, Functions Flex Consumption plan (code package deployment),
  Application Insights OpenTelemetry enablement.
- Preview, NEVER a key (distractor or an explanation note "(preview)" only): Cosmos DB change feed "all versions and
  deletes" mode; Cosmos DB full-text search multi-language support; DiskANN product quantization on PostgreSQL
  (`pg_diskann` v0.6+); `azure_ai` extension AI functions (in-database calls to Foundry / Azure OpenAI models); Flex
  Consumption container image deployment; Flex Consumption zero-downtime rolling updates for code packages;
  `az acr pack build` (Cloud Native Buildpacks); Redis 8.2 on Azure Managed Redis; Bicep samples on the Container Apps scale page use a `-preview` API
  version (never quote that version).
- Cosmos DB change feed: the change feed processor library is only in the .NET V3 and Java V4 SDKs; Python and Node.js use
  the change feed **pull model** with manual checkpoints (Learn). A Python question never keys "the Python change feed
  processor"; the guide's "change feed processor" skill in Python = pull model or the Functions Cosmos DB trigger.
- OpenTelemetry (T4.2): Learn now says new .NET/Node.js/Python apps use the **Microsoft OpenTelemetry Distro**
  (`pip install microsoft-opentelemetry`); apps already on the Azure Monitor OpenTelemetry Distro need no change; never
  initialize both. Production sets `APPLICATIONINSIGHTS_CONNECTION_STRING` as an environment variable (connection string
  in code = local dev/test only). Key the concept (distro + connection string), not a package or function name, unless the
  question quotes the Learn page it is checking.
- Retired / retiring / legacy, never a key for a new build: Azure Cache for Redis Basic/Standard/Premium (retire
  2028-09-30) and Enterprise/Enterprise Flash (retire 2027-03-31, disabled from 2027-04-01) -> Azure Managed Redis (the
  guide's name; the guide's doc list still says "Azure Cache for Redis"); Functions Consumption plan "(legacy)": Linux
  Consumption retires 2028-09-30 (migrate to Flex Consumption), v3 runtime on Linux Consumption stopped after 2026-09-30;
  Python Functions v1 model (`function.json`, `__init__.py`) -> v2 decorator model (`function_app.py`); Key Vault access
  policies "(legacy)" -> Azure RBAC (default for new vaults from API version 2026-02-01); ACR Docker Content Trust (cannot
  be enabled on new registries from 2026-05-31, removed 2028-03-31; Notary Project signing); Application Insights
  instrumentation keys and the classic SDKs -> connection strings + OpenTelemetry Distro.
- ACR Tasks: task runs are temporarily paused on Azure free credits (Learn); do not build a scenario on a free-credit
  subscription running ACR Tasks.

### AZ-305 Designing Microsoft Azure Infrastructure Solutions (added 2026-10-30)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305 ("Skills measured as
of April 17, 2026"), https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/ (Microsoft
Certified: Azure Solutions Architect Expert; "you must earn the Microsoft Certified: Azure Administrator Associate
certification") and the exam page (updated April 17, 2026).

| Item | Value |
|---|---|
| Length | Not on the exam pages. Learn's exam-duration page: role-based exams without labs 100 minutes, with labs 120; this bank assumes 100 |
| Questions | Not published. This bank assumes 50 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 identity, governance and monitoring 25-30%, D2 data storage 20-25%, D3 business continuity 15-20%, D4 infrastructure 30-35%; `exam-specs.json` stores the midpoints |
| Level | `expert` (a new level segment in the Azure tab) |

### SC-900 Microsoft Security, Compliance, and Identity Fundamentals (added 2026-10-30)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-900 ("Skills measured as
of October 21, 2026") and https://learn.microsoft.com/en-us/credentials/certifications/security-compliance-and-identity-fundamentals/
("You will have 45 minutes to complete this assessment").

| Item | Value |
|---|---|
| Length | 45 minutes |
| Questions | Not published. This bank assumes 45 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 concepts 10-15%, D2 Microsoft Entra 25-30%, D3 Microsoft security solutions 35-40%, D4 Microsoft compliance solutions 20-25%; `exam-specs.json` stores the midpoints |

### DP-900 Microsoft Azure Data Fundamentals (added 2026-10-30)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-900 ("Skills measured as
of July 21, 2026") and https://learn.microsoft.com/en-us/credentials/certifications/azure-data-fundamentals/ ("You will
have 45 minutes to complete this assessment").

| Item | Value |
|---|---|
| Length | 45 minutes |
| Questions | Not published. This bank assumes 45 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 core data concepts 25-30%, D2 relational data 20-25%, D3 non-relational data 15-20%, D4 analytics workload 25-30%; `exam-specs.json` stores the midpoints |

### SC-500 Implementing End-to-End Security Controls for Cloud and AI Workloads (added 2026-12-02)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-500 (page updated
2026-11-30, metadata ms.date 2026-04-26, footer "Last updated on 2026-05-13"; the guide has NO "Skills measured as of"
heading and no change table, so this bank records "skills as of 2026-04-26 (ms.date; no dated heading)", owner
2026-12-02) and https://learn.microsoft.com/en-us/credentials/certifications/cloud-and-ai-security-engineer-associate/
(Microsoft Certified: Cloud and AI Security Engineer Associate). All checked 2026-12-02.

| Item | Value |
|---|---|
| Length | 120 minutes ("You will have 120 minutes to complete this assessment") |
| Questions | Not published. This bank assumes 50 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 Manage identity, access, and governance 20-25%, D2 Secure storage, databases, and networking 25-30%, D3 Secure compute 20-25%, D4 Manage and monitor security posture 20-25%; `exam-specs.json` stores the midpoints (22.5 / 27.5 / 22.5 / 22.5, sum 95, unnormalized like AZ-104) |
| Item types | "You may have interactive components"; this bank only has multiple choice |
| Preview features | Same note as AI-901: mostly GA, commonly used preview features possible. Key answers stay on GA features |
| Languages | English, Japanese, Chinese (Simplified), Chinese (Traditional), Korean, German, French, Italian, Portuguese (Brazil), Spanish |
| Audience | Security engineer for cloud and hybrid; practical Azure + hybrid administration, strong Microsoft Entra ID, some Microsoft 365 administration |
| Predecessor | AZ-500 Microsoft Azure Security Technologies: exam and the Azure Security Engineer Associate certification retired 2026-08-31 (Learn). Learn does not call SC-500 its successor; AZ-500 is not in this bank, so nothing is shared |

SC-500 status facts (checked on Learn 2026-12-02; re-check a fact older than a few months before keying it):
- GA (no preview label found), fine to key: Defender for AI Services threat protection, Data and AI Security Dashboard,
  Defender CSPM secrets scanning, agentless machine scanning, Defender EASM, Defender for Storage, Defender for Key Vault,
  AVNM security admin rules (evaluated before NSG rules; Allow / Always Allow / Deny), Microsoft Entra Private Access,
  Azure Machine Configuration, Trusted launch (default for new Gen2 VMs), Sentinel data lake overview, Entra Agent ID,
  Agent Registry page in the Microsoft 365 admin center, Real-time protection for Agent 365 Tooling Servers.
- Preview, NEVER a key (distractor or an explanation note "(preview)" only): real-time protection for Copilot Studio
  agents and for Foundry agents (Defender page: "(Preview)"; Copilot Studio agents: tool invocations only; Copilot Studio
  "external threat detection and protection" page is "(preview)"; old onboarding retires 2026-12-23, tenant-level
  automatic onboarding public preview from 2026-11-22; without a blocking rule agents run in audit mode); Foundry agent
  guardrails and tool call / tool response intervention points (AZURE-status.md); AI gateway in Microsoft Foundry and the
  unified model API in API Management (key the GA APIM AI gateway policies instead, e.g. token limits); Agent execution
  environments condition in Conditional Access for agents; Graph API for Agent Registry; tenant-based Defender for Cloud
  connector in Sentinel (the subscription-based one is "(Legacy)"); Purview custom data risk assessments; Sentinel GDAP;
  Defender for Office 365 Sentinel connector.
- Not confirmed on Learn (check before keying anything): Security Store GA status, an agent "blast radius" page in
  Defender XDR (Exposure Management attack paths have "Blast radius"), a Purview Audit query page in Defender XDR (the
  `CloudAuditEvents` advanced hunting table exists).
- Licensing is keyed only where Learn states it (Conditional Access for agents: Microsoft 365 E7, or Agent 365 with at
  least Microsoft Entra P1 or Microsoft 365 E3). No prices.
- Retired / retiring / legacy, never a key for a new build: Azure Disk Encryption (retires 2028-09-15; Learn: encryption
  at host for new VMs, or confidential VM sizes); Key Vault access policies "(legacy)" (Azure RBAC recommended and the
  default for new vaults from API version 2026-02-01); NSG flow logs (retire 2027-09-30, no new ones; use virtual network
  flow logs); ACR Docker Content Trust (cannot be enabled on new registries from 2026-05-31, removed 2028-03-31; use
  Notary Project signing); Sentinel in the Azure portal (not supported after 2027-03-31; describe Defender portal steps);
  Log Analytics agent / AMA for most Defender for Servers features (agentless scanning + Defender for Endpoint; AMA only
  for the 500-MB ingestion benefit); Purview "DSPM for AI (classic)" and "DSPM (classic)" pages (use the guide's name
  "Microsoft Purview Data Security Posture Management (DSPM)" and avoid classic-only UI paths).

### AI-300 Operationalizing Machine Learning and Generative AI Solutions (added 2026-12-02)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-300 (page updated
2026-11-30, metadata ms.date 2026-02-18, footer "Last updated on 2026-11-23"; NO "Skills measured as of" heading and no
change table, so this bank records "skills as of 2026-02-18 (ms.date; no dated heading)", owner 2026-12-02) and
https://learn.microsoft.com/en-us/credentials/certifications/operationalizing-machine-learning-and-generative-ai-solutions/
(Microsoft Certified: Machine Learning Operations Engineer Associate; `/exams/ai-300/` redirects there; the slug
`...-operations-engineer-associate` 404s). All checked 2026-12-02.

| Item | Value |
|---|---|
| Length | 120 minutes ("You will have 120 minutes to complete this assessment") |
| Questions | Not published. This bank assumes 50 (mock length only) |
| Pass mark | Scaled score 700 or greater |
| Domains | D1 Design and implement an MLOps infrastructure 15-20%, D2 Implement machine learning model lifecycle and operations 25-30%, D3 Design and implement a GenAIOps infrastructure 20-25%, D4 Implement generative AI quality assurance and observability 10-15%, D5 Optimize generative AI systems and model performance 10-15%; `exam-specs.json` stores the midpoints (17.5 / 27.5 / 22.5 / 12.5 / 12.5, sum 92.5, unnormalized) |
| Item types | "You may have interactive components"; this bank only has multiple choice |
| Preview features | Same note as AI-901: mostly GA, commonly used preview features possible. Key answers stay on GA features |
| Languages | English only (the AI-300T00-A course is offered in more languages, the exam is not) |
| Status | Live: Pearson VUE scheduling, Practice Assessment available (Learn: practice assessments follow the end of beta), no retirement date |
| Audience | Data science background, Python, entry-level DevOps (GitHub Actions, CLIs); MLOps with Azure Machine Learning plus GenAIOps with Microsoft Foundry; IaC with Bicep and Azure CLI |
| Predecessor | DP-100 (exam retired 2026-06-01, Learn banner). Learn does not call AI-300 its successor; DP-100 is not in this bank. AI-103 overlaps D3-D5: shared questions in `tools/qgen/shares.json` |

### AI-500 Designing and Implementing Multi-Agent AI Solutions (added 2026-12-02)
Sources: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-500 (page updated
2026-11-30, metadata ms.date 2026-06-30, footer "Last updated on 2026-07-16"; NO "Skills measured as of" heading, so this
bank records "skills as of 2026-06-30 (ms.date; no dated heading)", owner 2026-12-02), the exam page
https://learn.microsoft.com/en-us/credentials/certifications/exams/ai-500/ and the certification page
https://learn.microsoft.com/en-us/credentials/certifications/multi-agent-ai-solutions-expert/ (Microsoft Certified:
Multi-Agent AI Solutions Expert; both updated 2026-09-29). All checked 2026-12-02.

| Item | Value |
|---|---|
| Length | NOT published (no "You will have N minutes" line on the exam or certification page). Learn's exam-duration page: role-based exams without labs 100 minutes, with labs 120; this bank assumes 100 like AZ-305 (owner 2026-12-02) |
| Questions | Not published. This bank assumes 50 (mock length only) |
| Pass mark | Scaled score 700 or greater (study guide) |
| Domains | D1 Architect multi-agent solutions 15-20%, D2 Develop multi-agent solutions in Azure 30-35%, D3 Evaluate, optimize, and monitor multi-agent solutions 20-25%, D4 Secure, govern, and deploy multi-agent solutions 20-25%; `exam-specs.json` stores the midpoints (17.5 / 32.5 / 22.5 / 22.5, sum 95, unnormalized) |
| Level | `expert`. Prerequisite: Microsoft Certified: Azure AI Apps and Agents Developer Associate (AI-103, in this bank), the only option |
| Item types | Not stated on the exam or certification page; this bank only has multiple choice |
| Preview features | Same note as AI-901: mostly GA, commonly used preview features possible. Key answers stay on GA features |
| Status | Probably beta (owner decision 2026-12-02 to add it now): English only, no Practice Assessment yet ("usually available within 8 weeks of the exam being out of beta"), minutes not published; schedulable through Pearson VUE, no retirement date. Learn never says "beta" or gives a GA date (announcements are on the Learn blog, not an allowed host). Re-check length and status before any change to `exam-specs.json` |
| Course | AI-500T00-A (4 days, Advanced, English); 4 learning paths in the Learn catalog (2026-10-28), although the certification page still says learning paths are not yet available |
| Audience | Expert; Python; Microsoft Foundry; Azure compute, network, storage and data; Microsoft Agent Framework, MCP, RAG, LangGraph |

AI-300 / AI-500 status facts (checked on Learn 2026-12-02; Foundry changes fast, re-check before keying; the general
Foundry list is `tools/qgen/AZURE-status.md`):
- Foundry GA overview (https://learn.microsoft.com/en-us/azure/foundry/concepts/general-availability, updated 2026-11-30).
  GA: Agents (core), Models (incl. managed compute), Fine-tuning, Evaluations (some evaluators preview), Tracing incl.
  Trace Replay (prompt, hosted and external agents), Tracing VNet, Red teaming, Insights, Quota, Toolboxes, Tools (check
  each tool's label), Guardrails for models, Publish to Copilot/Teams, Routines, Foundry IQ API (portal preview).
  PREVIEW, never a key: Monitoring, Cost, Operations, Compliance, Fleet, AI Gateway, Memory, Guardrails for agents,
  Guardrails controls and intervention (tool call / tool response points, spotlighting), Convert traces to evaluation
  datasets, Optimization (cluster analysis), Model leaderboards, Instant Access Models, stored completions, Voice Live,
  traces in agent builder, tracing of workflow agents; Agent optimizer is limited preview.
- Deployment naming (deployments overview, updated 2026-11-17): Learn now names two options. **Serverless API** is "the
  preferred and most capable deployment path" for Foundry Models (Azure OpenAI, models sold by Azure, select partner
  models), created in a Foundry resource ("No AI Hub required"), with deployment types Global Standard, Data Zone
  Standard, Standard, provisioned, batch and developer. **Managed compute** hosts open-source (Hugging Face collection),
  partner, NVIDIA NIM, industry and custom models on Microsoft-managed GPUs in a Foundry project (no hub; Global or Data
  Zone US/EU processing; no built-in content filtering; billed hourly per accelerator). Write "serverless API deployment"
  / "managed compute" as the guide does; never key "serverless API or managed compute needs a hub-based project" (older
  classic wording) and never key managed compute as preview (only LoRA adapters on managed compute are preview).
  Hub-based projects = Foundry (classic) portal; new investment is in Foundry projects.
- Retired / retiring / legacy, never a key for a new build: prompt flow in Foundry and Azure Machine Learning (retires
  2027-04-20, "no longer recommended for new development", migrate to Microsoft Agent Framework; guide T3.3 "prompt
  variants" is answered with evaluation runs and prompts versioned in Git); Foundry portal Workflows (preview, retired
  2026-12-01; use Agent Framework); Azure ML SDK v1 (deprecated 2025-03-31, support ended 2026-06-30) and CLI v1 (support
  ended 2025-09-30): only SDK v2 `azure-ai-ml` / `MLClient` and `az ml` CLI v2, never `Workspace.from_config`,
  `ScriptRunConfig`, `Run` or v1 ACI/AKS web services; Azure ML dataset drift monitors (retired 2025-09-01; use model
  monitoring); `azure/login` with `--sdk-auth` / `--json-auth` (use OpenID Connect federated credentials); Semantic Kernel
  and AutoGen for new agent code (use Agent Framework); classic threads/messages/runs (retire 2027-03-31).
- Azure ML model monitoring: data drift, prediction drift and data quality are GA; feature attribution drift, model
  performance (classification, regression) and generation safety and quality are preview (distractor or "(preview)"
  note only). AutoML test data, MLflow Projects, synthetic data generation for fine-tuning, fine-tuning on managed
  compute and Programmed Training are preview.
- Evaluators: GA quality (groundedness, relevance, coherence, fluency, similarity, F1, retrieval, document retrieval), GA
  risk and safety (violence, sexual, self-harm, hate/unfairness, indirect attack, protected material, code
  vulnerability), GA agent process evaluators (Tool Call Accuracy, Tool Selection, Tool Input Accuracy, Tool Output
  Utilization, Tool Call Success, Task Navigation Efficiency). Preview: Groundedness Pro, Response Completeness, Task
  Completion, Task Adherence, Intent Resolution, Customer Satisfaction, Output Quality and Tool Use Quality (composite),
  Prohibited actions and Sensitive data leakage (agent targets only).
- AI Red Teaming Agent: concept page and "Run AI Red Teaming Agent in the cloud" (Foundry SDK, incl. scheduled
  post-deployment runs) carry no preview label and the portal Red teaming feature is GA; "Run AI Red Teaming Agent
  locally" (Azure AI Evaluation SDK) is preview.
- AI-500 specifics: `a2a` tool (A2A v1.0) GA, `a2a_preview` (v0.3) preview and the default when no version is sent; MCP
  tool GA with `require_approval`, MCP long-running tasks preview; Logic Apps Standard as MCP server preview; per-agent
  Microsoft Entra agent identity GA, acting on behalf of the user preview; model router GA (Auto mode preview); APIM
  unified model API preview (AI gateway policies such as token limits and semantic caching are GA); Agent Framework
  Python/.NET GA, Go preview. Hosted agents: the concept page has no preview label but the private-link page still says
  "hosted (preview) agents": re-check before keying.
- Vector score threshold in Azure AI Search is preview (2026-11-01-preview API): guide "tuning similarity thresholds"
  is keyed with GA levers (k, hybrid with RRF, semantic ranker, chunking), threshold only as a "(preview)" note.

## Codes and task ids
- `AZ-900` (Azure Fundamentals), vendor `azure`, level `foundational`.
- `AI-901` (Azure AI Fundamentals), vendor `azure`, level `foundational`; tasks T1.1-T1.3 and T2.1-T2.4 are the guide's 7
  skill groups in order.
- `AI-103` (Azure AI Apps and Agents Developer – Associate), vendor `azure`, level `associate`; tasks T1.1-T5.2 are
  the guide's 14 skill groups in order.
- `AI-200` (Azure AI Cloud Developer – Associate), vendor `azure`, level `associate`; tasks T1.1-T4.2 are the guide's 9
  skill groups in order (2, 3, 2, 2 per domain).
- `AZ-305` (Azure Solutions Architect – Expert), vendor `azure`, level `expert`; tasks T1.1-T4.4 are the guide's 12 skill
  groups in order.
- `SC-900` (Security, Compliance, and Identity Fundamentals), vendor `azure`, level `foundational`; tasks T1.1-T4.4 are
  the guide's 14 skill groups in order.
- `DP-900` (Azure Data Fundamentals), vendor `azure`, level `foundational`; tasks T1.1-T4.3 are the guide's 11 skill
  groups in order.
- `SC-500` (Cloud and AI Security Engineer – Associate), vendor `azure`, level `associate`; tasks T1.1-T4.3 are the
  guide's 12 skill groups in order (3 per domain).
- `AI-300` (Machine Learning Operations Engineer – Associate), vendor `azure`, level `associate`; tasks T1.1-T5.2 are
  the guide's 14 skill groups in order (D1 3, D2 4, D3 3, D4 2, D5 2).
- `AI-500` (Multi-Agent AI Solutions – Expert), vendor `azure`, level `expert`; tasks T1.1-T4.3 are the guide's 12
  skill groups in order (D1 2, D2 4, D3 3, D4 3).
- `AZ-104` (Azure Administrator – Associate), vendor `azure`, level `associate`; tasks T1.1-T5.2 are the guide's 15 skill
  groups in order.
- Domains D1-D3 follow the study guide's order and names exactly.
- The guide's skill groups ("Describe cloud computing", ...) are this bank's tasks T1.1-T3.4, in guide order,
  recorded in `tools/qgen/tasks.json` (Korean) and `data/exam-tasks.json` (English, the guide's wording).

## Writing rules
- Use current product names: **Microsoft Entra ID** (never Azure AD / Azure Active Directory, except to say
  "formerly Azure AD" once in a background section), Microsoft Entra Domain Services, Microsoft Defender for Cloud
  (not Azure Security Center), Microsoft Purview, Microsoft Cost Management, Azure Monitor (Log Analytics,
  alerts, Application Insights).
- Retired or retiring, never a key answer: Basic SKU public IPs and Basic Load Balancer (retired 2025-09-30);
  Azure Blueprints (preview, retiring 2027-01-31, phased from 2026-07-31; successor Deployment Stacks and
  Template Specs). Do not test preview-only features.
- No prices, SLA percentages or quotas unless the reviewed Learn page states them and they are stable; prefer
  describing the effect ("pay only while the VM runs") over numbers.
- Region pairs: Microsoft's own page warns that deploying into a pair does not by itself give high availability or
  failover; never imply automatic failover from pairing alone. Many newer regions are nonpaired and use
  availability zones.
- AI-901 is a fundamentals exam for beginning developers: stems mix concepts (responsible AI, workloads, how generative
  models work) with light hands-on Foundry scenarios (deploy a model, write a prompt, a small Python client, a single agent,
  Content Understanding analyzers). Use current names checked on Learn: Microsoft Foundry (formerly Azure AI Foundry),
  Foundry Tools (formerly Azure AI services), Azure Speech / Azure Language / Azure Content Understanding in Foundry
  Tools, Foundry Agent Service. Keep code to a few lines; never test SDK syntax trivia Learn does not show.
  Status facts checked during the AI-901 and AI-103 reviews (GA/preview/retired, current names): read
  `tools/qgen/AZURE-status.md` before any AI-901, AI-103, AI-300 or AI-500 work.
- AI-103 is a developer associate exam: stems are build/configure/troubleshoot scenarios in Microsoft Foundry (models,
  agents, RAG with Azure AI Search, evaluation, tracing, guardrails, Content Understanding, Speech, Language,
  Translator). Short code (Python SDK, REST) and settings are fine when shown on Learn. Apply every naming and status fact in
  `tools/qgen/AZURE-status.md`; check GA vs preview for each keyed feature (Foundry changes fast).
- AI-200 is a developer associate exam (the developer role the retired AZ-204 covered): build/configure/troubleshoot scenarios with short
  **Python** snippets (SDK calls such as `CosmosClient` / `SecretClient` with `DefaultAzureCredential`, psycopg SQL, KQL,
  Kubernetes YAML, `az` commands) when shown on Learn; never memorised SDK trivia (argument order, exact class names Learn
  does not show). The AI angle is data plumbing for AI apps: embeddings storage, vector search, RAG retrieval with metadata
  filters, semantic cache, async processing of AI jobs. Model, agent and Foundry work belongs to AI-103: Foundry or Azure
  OpenAI appear only as the embedding / chat endpoint in context, never as the thing tested. Names: Azure Managed Redis
  (not Azure Cache for Redis), Microsoft Entra ID, Microsoft Foundry, Azure Container Apps, Azure Kubernetes Service (AKS),
  Azure Database for PostgreSQL flexible server. Apply the AI-200 status list above to every keyed feature; distractors
  are real Azure services or real SDK / config options.
- AZ-305 is a design exam: stems are short requirement scenarios ("A company needs ... Which solution should you
  recommend?") that test choosing between services and tiers and the trade-offs (cost, availability, RPO/RTO, security,
  operations). No CLI syntax or portal clicks. The real exam uses long case studies; keep stems short (stem-length gate)
  and put the deciding requirement in the stem.
- SC-900 is a fundamentals exam across Microsoft Entra, Defender XDR, Defender for Cloud, Sentinel and Purview: stems
  describe a need and ask which capability or concept fits. Many of these products are Microsoft 365 services; check
  names and licensing-free facts on learn.microsoft.com (entra/, defender-xdr/, purview/, azure/sentinel/). Use
  current names (Microsoft Defender XDR, not Microsoft 365 Defender; Microsoft Purview, not Microsoft 365 compliance).
- DP-900 is a data fundamentals exam: describe data concepts, relational and non-relational services, analytics
  (Microsoft Fabric, Azure Databricks) and Power BI. Facts from learn.microsoft.com (azure/, fabric/, power-bi/,
  training/modules for DP-900). Azure Database for MariaDB is on the retirement path (Learn: migrate to Azure Database for MySQL); Azure Synapse Analytics is still documented but
  Microsoft points new analytics to Fabric — check status before keying Synapse.
- AZ-900 is a fundamentals exam: stems test choosing and describing services, not CLI flags or portal clicks.
- AZ-104 is an administrator exam: stems are hands-on scenarios (configure, troubleshoot, interpret). Concrete settings,
  role names, `az`/PowerShell commands, ARM/Bicep snippets and portal blades are fine when each detail is checked on
  Learn; keep snippets short (a few lines in backticks) and never test memorised syntax trivia that Learn does not show.
  Keep scenarios short and concrete (a small company, a specific need) and distractors real Azure services.
- SC-500 is a security engineer associate exam: hands-on configure / troubleshoot / interpret scenarios like AZ-104, but
  security-first (Entra ID, Key Vault, Azure Policy, storage/SQL/network controls, VMs, containers, app platforms, AI apps
  and agents, Defender for Cloud, Sentinel, Security Copilot). Settings, role names and short `az`/KQL snippets are fine when
  shown on Learn. Many products live in Microsoft 365 / Defender portals: check them on learn.microsoft.com (entra/,
  defender-cloud-apps/, defender-xdr/, purview/, azure/sentinel/, copilot/security/, microsoft-365/admin/). Names:
  Microsoft Entra ID, Microsoft Defender for Cloud, Microsoft Defender XDR, Microsoft Purview, Azure Machine Configuration
  (not Guest Configuration), Microsoft Foundry, Foundry Agent Service. AI security (T3.1) and Security Copilot (T4.3) move
  fast: one fact per question, cite the page, re-check GA/preview at review against the SC-500 status list above.
- AI-300 is an associate operations exam in two halves: Azure Machine Learning MLOps (D1-D2) and Foundry GenAIOps
  (D3-D5). Stems are build / automate / troubleshoot scenarios; short `az ml` CLI v2 YAML, `azure-ai-ml` SDK v2, MLflow,
  Bicep and GitHub Actions snippets are fine when shown on Learn. SDK/CLI v2 only, MLflow for tracking and registration,
  OpenID Connect for GitHub Actions. Deployments follow the naming fact above (serverless API in a Foundry resource,
  managed compute for open-source and custom models; no hub requirement). Check every Foundry monitoring or continuous
  evaluation item against the GA list (Monitoring is preview: test the concept, key evaluations, tracing, Azure Monitor
  metrics and Cost Management). No prices; PTU sizing only with the numbers Learn shows for that model.
- AI-500 is an expert design-and-build exam for multi-agent systems (prerequisite AI-103). Stems are architecture and
  implementation trade-offs: pattern, protocol, state tier, identity, guardrail point, release method; short Python
  (Agent Framework, Foundry SDK) only when shown on Learn; keep stems short with the deciding requirement in the stem.
  Generic ideas (orchestration patterns, context-window failure modes, DTAP / blue-green / canary, LLM-as-a-judge) are
  tested through Azure services, with facts from learn.microsoft.com only (agent-framework/, azure/foundry/,
  azure/api-management/, azure/azure-functions/, entra/). LangGraph, LangChain and Hugging Face only as far as Learn
  shows them (Foundry LangChain/LangGraph pages, hosted agents, managed compute); never key open-source API syntax.
  Stems may use the guide's pattern words (hub-and-spoke, peer-to-peer, orchestrator-subagent); options and explanations
  map them once to the Agent Framework name (Magentic / group chat manager, handoff, concurrent, sequential). The guide
  asks for several preview features (agent guardrails at tool call / tool response, memory, continuous monitoring): test
  the design idea, the key never depends on the preview feature, and the explanation names its status. Every question
  needs multi-agent or system scope (two or more agents, shared state, per-agent identity, release of a system): do not
  restate AI-103 associate questions.
- AI-300 and AI-500 overlap on evaluation and tracing (AI-300 T4.1/T4.2, AI-500 T3.1/T3.3): each new question is written
  once, in the exam the batch plan names, and shared into the other with `+AI-xxx:Dy` in the block header (qgen
  2026-12-02 gives a header-shared question only the domain in the other exam, `examTask` null there).
- Write in the detailed style of CLAUDE.md (G/W/X/T), and cite the Learn page you checked in your report (not in
  the question text).
