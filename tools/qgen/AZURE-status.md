# Microsoft Foundry / Azure AI status facts (AI-901, AI-103, AI-300, AI-500)

Facts that reviewers confirmed on learn.microsoft.com while building the AI-901 and AI-103 banks. Foundry changes
fast: a keyed answer must rest on a GA feature, so re-check a fact here on Learn (`python3 tools/learn_fetch.py
--grep ...`) when it is older than a few months, and add new findings with their date. AZ-900/AZ-104 writers do not
need this file.

Checked during the AI-901 reviews (2026-10-29): "Guardrails (previously content filters)"; roles Foundry User (formerly
Azure AI User), do not use Azure AI Developer or Cognitive Services* roles for Foundry projects; agents use agents +
conversations + responses (classic threads/messages/runs deprecated, retire 2027-03-31); Azure Language key phrases,
sentiment/opinion mining and summarization are "legacy" (retire 2029-03-31; PII, language detection, NER are core);
Language Studio retires 2027-03-20; Image Analysis v3.2/v4.0 and Custom Vision retire 2028-09-25 (never key them);
dall-e-3 retired 2026-03-04, GPT-image-2 and the GPT-image-2.5 models are GA while GPT-image-1/1-mini/1.5 are limited-access preview; Realtime API
with gpt-realtime and Voice Live API are GA, gpt-audio chat completions uses a preview API version.
Checked during the AI-103 reviews (2026-10-30): Azure OpenAI On Your Data retired 2026-10-14; Foundry portal workflows
retire 2026-12-01 (use Microsoft Agent Framework; Python/.NET not labelled preview); Connected Agents not in the new
Agent Service, a2a tool (A2A v1.0) GA; Memory, agent guardrails, Task Adherence/Intent Resolution/Task Completion
evaluators, the agent Monitor tab metrics and Sora 2 are preview (AI Red Teaming Agent: corrected 2026-12-02, see below); Foundry IQ knowledge bases are
GA (updated 2026-12-02: Search REST 2026-10-01 GA adds model-backed query planning, answer synthesis, low/medium reasoning
effort, messages input, indexed SharePoint/file sources and Content Understanding semantic chunking; `auto` effort,
Microsoft Retriever 1, remote SharePoint/MCP/Fabric/Work IQ sources stay preview; 2026-04-01 was minimal extraction only); model
router GA (session affinity and routing metadata preview); Translator text API 2026-06-06 GA with NMT or LLM choice;
LLM Speech GA; Content Understanding pro mode existed only in a retired preview API; capacity units per TPM vary by model.

## Status notes 2026-11-17 (AI-901 hard layers)
- Language PII for conversations: GA versions exist; only the newest API/model version is Preview. Native-document PII samples use a `-preview` API version: never key.
- Programmed Training: Preview (distractor only).
- Fine-tuned model deployments: Data Zone Standard is US-only.
- Guardrails (Foundry): blocking level High blocks low+medium+high; the classic content-filter page words it as a severity threshold where Low is strictest. Questions must say which wording they use.

## Status notes 2026-12-02 (AI-300 / AI-500 registration; full lists in AZURE.md, AI-300 / AI-500 status facts)
- AI Red Teaming Agent: no longer preview as a whole. Concept page and "Run AI Red Teaming Agent in the cloud" (Foundry SDK,
  incl. scheduled post-deployment runs) have no preview label (pages updated 2026-11-24); GA overview lists Red teaming GA.
  Only "Run AI Red Teaming Agent locally" (Azure AI Evaluation SDK) is "(preview)". Key cloud/portal red teaming; local only with a note.
- Deployments overview (updated 2026-11-17): options are Serverless API (preferred; Foundry resource, no AI hub; Global Standard,
  Data Zone Standard, Standard, provisioned, batch, developer types) and managed compute (open-source/Hugging Face, partner, NIM,
  custom models; Foundry project, no hub; Global or Data Zone US/EU; no built-in content filtering). GA overview: Models GA
  "(see Managed compute in Microsoft Foundry)"; managed compute pages have no preview label (LoRA adapters on managed compute are preview).
  Published AI-103 Q015205 keys "managed compute is still preview, without an SLA" and Q007251's explanation calls it preview with
  global-only processing: both need a fix batch.
- Workflows (Foundry portal) retired 2026-12-01 (GA overview: "Foundry is retiring workflows on December 1, 2026"); prompt flow
  retires 2027-04-20 (no new development).
