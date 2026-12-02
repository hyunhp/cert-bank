# AI-500 batch plan (topics owned per batch)
Exam: AI-500 Designing and Implementing Multi-Agent AI Solutions (expert; Microsoft Certified: Multi-Agent AI Solutions
Expert; prerequisite AI-103). Guide read 2026-12-02; skills as of 2026-06-30 (ms.date; no dated heading). Probably beta
(English only, no practice assessment, minutes not published: 100 assumed). Rules and facts: `tools/qgen/AZURE.md` (AI-500
section, AI-300 / AI-500 status facts) and `tools/qgen/AZURE-status.md`. Facts from learn.microsoft.com only (LangGraph,
LangChain, Hugging Face only as far as Learn shows them); `# src: <url>` lines. Header `@ AI-500 Dx Tx.y <level> <kind>`.

## Counts
- Target 250 = weight midpoints 17.5/32.5/22.5/22.5 of 95: D1 46, D2 86, D3 59, D4 59.
- Shared from AI-103 (`tools/qgen/shares.json` rule `AI-500`, 24 ids; coordinator runs `qgen share AI-500`): T1.1 1, T2.3 2,
  T2.4 10, T3.1 4, T3.3 6, T4.1 1 (D1 1, D2 12, D3 10, D4 1).
- Shared from AI-300 b08 (`+AI-500:D3` headers, written there to agent/system scope): 8 in D3 (agent evaluation, tool
  evaluators, agent tracing, CI evaluation gate). Domain only, no AI-500 task (qgen limit, AZURE.md).
- New 218: D1 45 (T1.1 25, T1.2 20), D2 74 (T2.1 14, T2.2 22, T2.3 16, T2.4 22), D3 41 (T3.1 10, T3.2 16, T3.3 15),
  D4 58 (T4.1 22, T4.2 16, T4.3 20).
- Every new question needs multi-agent or system scope (2+ agents, shared state, per-agent identity, release of a system);
  grep the shared AI-103 ids and AI-103 questions on the topic first and never restate them.

## Mix per batch
- Multi-answer about 17%: 5 "(Select TWO)" per 25-26 batch, 4 per 20-22, 3 per 15-16 (42 of 218). Select TWO = 5 choices A-E.
- Expert exam: 4 `expert` per batch (40), the rest mostly `advanced`, a few `applied` (at most 6 per batch). Length targets as
  SC-500 PLAN (`tier_of`); stems short with the deciding requirement in the stem.
- Kinds: mostly tradeoff, use-case, troubleshooting, comparison; definition at most 2 per batch.
- Keys GA only. Guide items on preview features (agent guardrails at tool call / tool response, Memory, continuous monitoring,
  synthetic data) test the design idea; the key never depends on the preview feature; the explanation names its status.

| Batch | Tasks (count) | Total | Owns | Leave to |
|---|---|---|---|---|
| b01 | T1.1 (25) | 25 | goal decomposition (workflow vs agent vs tool; single vs multi-agent), subagents + control loops (max iterations, stop conditions), HITL placement, personas / scope / autonomy levels / behavioral guidelines, tool scopes + permission boundaries + auth method choice, protocol choice (MCP vs A2A vs function calling vs messaging), HAX + responsible AI controls, short- vs long-term memory and context sharing, model family fit (reasoning vs small vs model router) | when not to use multi-agent (shared Q007273); Entra agent identity details (b08) |
| b02 | T1.2 (20) | 20 | integration components (toolboxes, APIM, Azure AI Search / Foundry IQ routing), Zero Trust (per-agent identity scoping, lateral movement, compliance control mapping), state tiers (session, shared team state, long-term semantic memory; Cosmos DB, AI Search; tenant isolation, TTL), compute (prompt vs hosted agents, Container Apps, Functions, AKS), observability + monitoring components (trace correlation, replay capture, drift detection), SDLC tools (dev containers, VS Code Foundry extension, azd / `az`, dependency management, AI instructions files) | trace implementation (b07) |
| b03 | T2.1 (14), T2.2 context + memory (12) | 26 | few-shot examples, dynamic context injection, defensive guidelines (prompt injection, untrusted tool text), prompt lifecycle, context-aware multi-agent behaviors, fine-tune strategy (when, data, frequency; SFT/DPO/RFT concept); context accumulation / retrieval / injection / compaction (Agent Framework context providers), memory security, PII, retention, session management (Foundry Memory preview: note only) | multi-agent RAG (b04) |
| b04 | T2.2 knowledge (10), T2.3 (16) | 26 | multi-agent RAG (chunking, embedding quality, hybrid + semantic ranker, retrieval precision), knowledge via AI Search / Foundry IQ / MCP sources; function calling + schemas, specified vs dynamic tool use (toolboxes), MCP servers on Azure Functions and API Management (Logic Apps MCP server preview: distractor), tool error handling + fallbacks + timeouts, tool result validation | MCP key in connection and remote hosting (shared Q007392, Q007394); A2A (b05) |
| b05 | T2.4 (22) | 22 | guide pattern words mapped to Agent Framework (hub-and-spoke / orchestrator-subagent, peer-to-peer, parallel), group chat, HITL (overrides, edge cases, request info), caching (prompt caching >=1,024-token prefix, APIM semantic cache, response cache), spawning limits + batching + concurrency, A2A security (agent cards, roles) beyond the shared items, Agent Framework vs LangChain / LangGraph on Foundry, Hugging Face via managed compute, middleware (logging, authorization, exception handling) | sequential / concurrent / handoff / Magentic basics, checkpoints, approvals, A2A version (shared Q007261, Q007275, Q007399, Q007400, Q015221, Q007193, Q007194, Q007393, Q015249, Q007402) |
| b06 | T3.1 (10), T3.2 (16) | 26 | human review process in Foundry (evaluation results, annotations), evaluations for memory, knowledge and prompts (A/B runs) at system scope; parallelism vs rate limits (TPM/RPM, 429 retry-after, PTU), context failures (sliding-window amnesia, summary drift, vector-only recall, entity continuity) + fixes, LLM-as-a-judge, synthetic data (preview concept), semantic optimization and user feedback loops | tool evaluators (shared Q007404, Q007406, Q015219, Q015248 and AI-300 b08) |
| b07 | T3.3 (15) | 15 | reliability monitoring (agent health, workflow failure, drift, quality regression, remediation), availability + SLA adherence (Azure Monitor alerts, health), token optimization (limits, loop controls, tool-call caps), cost (quotas, allocations, chargeback by tags/projects), correlation IDs across agents, alerting on traces | single-agent trace reading, retention, redaction (shared Q007195, Q007279, Q007281, Q007282, Q007403, Q007405; AI-300 b08) |
| b08 | T4.1 (22) | 22 | RBAC for Foundry + agent consumers, network boundaries (private link, VNet injection), access policies, per-agent Entra agent identity (app-only GA; on-behalf-of user preview), OAuth 2.0 and OBO flows for tools, user impersonation risks, API keys in connections vs Key Vault, Key Vault (RBAC, rotation, certificates, encryption/CMK), shift-left with AI Red Teaming Agent (cloud/portal GA; local run preview) | MCP allowed_tools (shared Q007192); guardrails (b09) |
| b09 | T4.2 (16) | 16 | guardrails at user input, tool call, tool response and output (design; agent and tool points preview), custom guardrails (blocklists, custom categories, domain rules in code or middleware), guardrail testing with synthetic and adversarial sets | red teaming (b08) |
| b10 | T4.3 (20) | 20 | DTAP vs blue/green vs canary, multi-environment releases + rollback (agent versions), release management, test strategy (unit, regression, integration, automated evaluations as gates), CI/CD with IaC (Bicep / azd, GitHub Actions or Azure Pipelines) | evaluation gate details (AI-300 b06/b08) |

Totals new: D1 45, D2 74, D3 41, D4 58 = 218; with 24 shared from AI-103 and 8 from AI-300 = 250. Select TWO 42, expert 40.
Hot spots (single owner): decomposition b01; state tiers and compute b02; context and memory b03; MCP hosting and tool
errors b04; orchestration patterns, caching and middleware b05; context failures and rate limits b06; reliability and cost
monitoring b07; agent identity and Key Vault b08; guardrail points b09; release methods b10.
Waves (about 4 writers at a time, after AI-300 b08 is ingested): b01, b02, b03, b04; then b05, b06, b07, b08; then b09, b10.

## Change 2026-12-02 (coordinator)
qgen header sharing (`+AI-500:D3`) gives no task in the target exam, so AI-300 b08 does NOT share into AI-500.
AI-500 b07 writes the 8 agent/system-scope evaluation and tracing questions itself (b07 = T3.3 15 + T3.1 8 = 23),
on different scenarios from AI-300 b08. New AI-500 total: 226 + 24 shared = 250.
