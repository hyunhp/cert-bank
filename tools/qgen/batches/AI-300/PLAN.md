# AI-300 batch plan (topics owned per batch)
Exam: AI-300 Operationalizing Machine Learning and Generative AI Solutions (associate; Microsoft Certified: Machine Learning
Operations Engineer Associate). Guide read 2026-12-02; skills as of 2026-02-18 (ms.date; the guide has no dated heading).
Rules and facts: `tools/qgen/AZURE.md` (AI-300 section, AI-300 / AI-500 status facts: GA-only keys, preview never-key list,
retired list, deployment naming) and `tools/qgen/AZURE-status.md`. Facts from learn.microsoft.com only; `# src: <url>` lines.
Header `@ AI-300 Dx Tx.y <level> <kind>`.

## Counts
- Target 250 = weight midpoints 17.5/27.5/22.5/12.5/12.5 of 92.5: D1 47, D2 74, D3 61, D4 34, D5 34.
- Shared from AI-103 (`tools/qgen/shares.json` rule `AI-300`, 36 ids; coordinator runs `qgen share AI-300`): T3.1 3, T3.2 6,
  T4.1 8, T4.2 9, T5.1 8, T5.2 2 (D3 9, D4 17, D5 10).
- New 214: D1 47 (T1.1 16, T1.2 14, T1.3 17), D2 74 (T2.1 26, T2.2 12, T2.3 22, T2.4 14), D3 52 (T3.1 20, T3.2 16, T3.3 16),
  D4 17 (T4.1 9, T4.2 8), D5 24 (T5.1 6, T5.2 18).
- Evaluation/tracing shared with AI-500: AI-300 b08 writes them; 8 of its 17 (agent targets, tool evaluators, agent trace
  spans, CI evaluation gate for an agent) carry `+AI-500:D3` and are written to agent/system scope. AI-500 b06/b07 do not
  rewrite those topics. Header sharing gives AI-500 the domain only (no task; see AZURE.md).
- Before writing, grep the shared AI-103 ids and published AI-103 questions on the topic: new scenarios, operations angle.

## Mix per batch
- Multi-answer about 17%: 5 "(Select TWO)" per 26-30 batch, 4 per 22-23, 3 per 16-18 (39 of 214). Select TWO = 5 choices A-E.
- Levels: 2 `expert` per batch; the rest half `applied`, half `advanced`. Length targets as SC-500 PLAN (`tier_of`).
- Kinds: spread use-case, troubleshooting, comparison, tradeoff; definition at most 3 per batch.
- Keys GA only; preview only as distractor or "(preview)" note. SDK/CLI v2 only. No prices.

| Batch | Tasks (count) | Total | Owns | Leave to |
|---|---|---|---|---|
| b01 | T1.1 (16), T1.2 (14) | 30 | workspace + dependent resources (Storage, Key Vault, ACR, Application Insights), datastores (Blob, ADLS Gen2; identity vs credential access), compute instance vs cluster vs serverless compute vs attached Kubernetes (idle shutdown, min nodes 0, low priority), workspace RBAC (AzureML Data Scientist, Compute Operator, custom roles) + managed identity; data assets (uri_file / uri_folder / mltable, versions), environments (curated vs custom, Docker build context, conda), components (YAML inputs/outputs), registries (cross-workspace/region sharing) | managed VNet, Bicep, GitHub (b02) |
| b02 | T1.3 (17), T3.1 IaC + network (10) | 27 | ML: GitHub Actions with OIDC federated credentials (`--sdk-auth` deprecated), `az ml` CLI v2 in workflows, Bicep for workspace + private endpoints, managed VNet modes (allow internet outbound / allow only approved outbound; one-way), Git in compute instances and repo layout. Foundry: Bicep / `az` for Foundry resource + project + model deployment, private link + public network access off, Agent Service VNet injection, private DNS zones | Foundry roles and identity (b06); shared Q007254/Q007257/Q015241 cover quota, deploy RBAC, subnet delegation |
| b03 | T2.1 (26) | 26 | MLflow tracking (autolog, metrics, artifacts, tracking URI), AutoML (task types, primary metric, featurization, limits; test data preview), notebooks on compute instance, sweep jobs (search space, random/grid/Bayesian, bandit/median/truncation, max trials/concurrency), command jobs (code, environment, inputs), distributed training (PyTorch DDP, DeepSpeed, instance_count/process_count, data vs model parallel), pipelines (components, data passing, schedules), compare jobs | model registration (b04) |
| b04 | T2.2 (12), T2.4 (14) | 26 | feature store + feature retrieval spec packaged with the model, register MLflow model from a job, Responsible AI dashboard (error analysis, fairness, interpretability, counterfactuals), model versions + archive; model monitoring GA signals (data drift, prediction drift, data quality; reference data choice), production data collection, alerts + Event Grid / schedules to trigger retraining (feature attribution drift and model performance = preview) | endpoints (b05) |
| b05 | T2.3 (22) | 22 | managed online vs Kubernetes online vs batch endpoints (model and pipeline component deployments), MLflow no-code deploy vs scoring script, instance types + autoscale, local endpoints + `get-logs`, troubleshooting (container start, OOM, auth, quota), blue/green + mirror traffic + traffic %, rollback | monitoring (b04) |
| b06 | T3.1 platform (10), T3.3 (16) | 26 | Foundry resource vs project, hub-based (classic) vs Foundry project, roles (Foundry User, Foundry Agent Consumer, Foundry Project Manager, Foundry Account Owner, Foundry Owner), managed identity + keyless auth, project connections; prompts: system message + few-shot design, prompt variants compared with evaluation runs, prompts as files in Git with PR review + CI evaluation gate (prompt flow retiring 2027-04-20: distractor only) | evaluator details (b08) |
| b07 | T3.2 (16) | 16 | serverless API vs managed compute (naming fact in AZURE.md; no hub requirement), deployment types (Global / Data Zone / Regional; Standard vs provisioned vs batch), model selection for a use case (reasoning vs small vs embedding, region and feature availability), model version + upgrade policy, quota per model/region/type, fine-tuned model deployment types | PTU sizing, spillover, reservations, in-place version migration (shared AI-103 Q007228, Q007253, Q015203, Q015224, Q015240, Q015243) |
| b08 | T4.1 (9), T4.2 (8), T5.1 (6) | 23 | evaluation datasets (JSONL) + data mapping, quality evaluators, risk and safety evaluators, custom evaluators (code vs prompt), evaluation in GitHub Actions as a release gate, red teaming (cloud/portal GA); tracing (OpenTelemetry, Application Insights, span analysis, redaction), Azure Monitor metrics for deployments (latency, tokens, 429s), token usage + cost (Cost Management), continuous monitoring concept (preview: concept only); RAG: relevance metrics + A/B comparison of runs, embedding fine-tuning vs model choice, threshold (preview note) | shared AI-103 evaluator/tracing/RAG items (see shares.json); 8 items carry `+AI-500:D3` |
| b09 | T5.2 (18) | 18 | when to fine-tune vs RAG vs prompt, SFT vs DPO vs RFT (graders), training/validation files, hyperparameters (epochs, batch size, LR multiplier), job metrics and checkpoints, evaluate fine-tuned vs base, synthetic data (preview, concept only), development-to-production life cycle | overfitting from loss (shared Q015250), idle deployment cost (shared Q007231) |

Totals new: D1 47, D2 74, D3 52, D4 17, D5 24 = 214; with 36 shared = 250. Select TWO 39, expert 18.
Hot spots (single owner): GitHub Actions + Bicep b02; MLflow tracking b03 (registration b04); model monitoring b04;
endpoints and safe rollout b05; Foundry roles b06; deployment options b07; evaluators and tracing b08; fine-tuning b09.
Waves (about 4 writers at a time): b01, b02, b03, b04; then b05, b06, b07, b08; then b09.

## Change 2026-12-02 (coordinator)
b08 writes no `+AI-500` header shares (no task mapping in the target exam); AI-500 b07 covers its own agent-scope evaluation/tracing.
