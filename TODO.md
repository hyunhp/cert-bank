# TODO

## Now (warm start — keep this section current; update it with every merge)
Updated 2026-12-01 (branch exam-lists, tech debt, owner approved): one exam list. `exam-specs.json` holds `name`/`vendor`/`level`/`lastDay` per exam (key order = display order), `_vendors` = tab order. `build.py` writes the inline `// <exam-list>` block (`EXAM_LIST`, `LAST_DAY`, `VENDORS`) in index.html + study.html and `?v=` content stamps on site.css/chrome.css in every page; site_test (`build.py --check`) fails when stale. Gone: hand lists EXAMS/EXAM_LEVEL/LAST_DAY/VENDORS (index.html), STUDY_EXAMS/VENDORS (study.js), regex parse in build.py. Study page now uses the bank's order and name (DBX-ASD 'Associate Developer for Apache Spark'). New exam = exam-specs entry (+ `_vendors` for a new vendor), `build.py`, `make_og.py`.
Updated 2026-12-01 (PR faster-first-load): first load starts the data chain in <head> (`window.qbEarly`: exams-index, linked exam file, 4 meta files; main script takes each once via `takeEarly`), and renderList draws 30 cards at once then the rest in chunks of 120 (`FIRST_CARDS`, `CARD_CHUNK`, `renderToken`). Local A/B, 4G + 4x CPU, 20 runs: first card p50 1714 -> 1534 ms, p95 2040 -> 1800 ms. `performance.mark('qb-first-card')` for perf tests. Tech-debt survey 2026-12-01: report in session notes (top items: superseded fix blocks can revert fixes, no CI, MOCK_VERSION untested, dated static pages, stale README counts, TODO Now is a log, hand-kept exam lists, icon packs only in scratchpad, prose-only rules).
Updated 2026-12-01 (PR diagrams-w4): questions added/rewritten after the diagram screening (PRs 193-206, 185 ids) screened: 6 new diagrams (Q001324, Q004120, Q006356, Q014144, Q015345, Q015351; 915 total); 4 existing diagrams redrawn because their key changed (Q001323 ARC Region switch, Q000050 Amazon Quick, Q000549 Quick name, Q002144 caption). Rule: when a fix batch changes a key, check diagrams/<id>.json. Live latency (2026-12-01, 40 runs, phone viewport): cold first question p95 1.11 s / p100 1.24 s; 4G + 4x CPU p95/p100 2.32 s; reveal p95 0.12 s; diagram p95 0.30 s (script in scratchpad, not committed).
Updated 2026-12-01 (PR durable-functions): Lambda durable functions (GA; executions up to 1 year, checkpoint/replay, waits/callbacks without compute charge) added: DVA-C03 b07 (6, Task 1.2) and SAP-C03 b10 (5, Skill 1.1.4 names 'durable Lambda functions'); blind solve 11/11, 6 reviewer fixes. Not added to DOP-C02/SAA-C03 (guides predate it). Diagram Q004371 re-laid so the DX path and the IPsec tunnel both start at the customer gateway.
Updated 2026-12-01 (PR audit-2026-12): random audit of 200 questions (seeded, by vendor; `cues/audit-2026-12-r1..r5.json`): 182 ok, 15 minor, 3 error (ambiguous stems Q001745, Q014590, Q010185); every key held on blind solve; est. error rate ~1.5%, minor ~7.5%. Stray 'B. A=Name' option prefix fixed in 660 explanations (`qgen/fix_letter_prefix.py`; qgen strips it; explain_format_test guards). Docs drift: Lambda max timeout is now 1,800 s / 30 min (Managed Instances async/ESM 5,400 s): 116 questions checked (`cues/lambda-timeout-2026-12.json`): 13 rewritten (blind solve 13/13), 49 explanations, study plans CLF/DVA-C03/SAA/SAP-C03 and DEA/SAP-C03 guides EN/KO updated. Durable functions (up to 1 year) exist: not keyed anywhere yet.
Updated 2026-12-01 (PR diagrams-w3): 290 non-AWS explanation diagrams (909 total): GCP 111 (PSE 31, PCA 29, PDE 20, ACE 18, GAIL 8, CDL 5), Azure 108 (AZ-305 35, AZ-104 23, AI-103 20, DP-900 16, SC-900 7, AI-901 4, AZ-900 3), Databricks 38 (ASD 0), HashiCorp 33 (+12 samples). Sources tools/diagrams/src/v-g1..g8.txt, screening lists tools/diagrams/v-g*-screen.json. Sprites: azure 153 KB, gcp 65 KB, generic 51 KB (loaded only for those exams). No icons for Fabric/Power BI, Model Armor, Secure Web Proxy, Entra ID (tenant-properties icon used): generic icons + labels.
Updated 2026-12-01 (PR diagrams-vendors): diagram engine is multi-vendor: per-vendor sprites (assets/{aws,azure,gcp,generic}-icons.svg, loaded only when a spec needs them; AWS sprite unchanged), spec `sprite`, DSL `@Q.. sprite=azure` + `az:/gcp:/gen:` aliases (`dsl.py --aliases azure`), group types for Azure/GCP/Databricks/HashiCorp, check.py icon terms for Azure/GCP, 18 hand-made neutral generic icons (tools/diagrams/icons/generic; no vendor logos for Databricks/HashiCorp). 12 sample diagrams (src/v-samples.txt). Icon packs needed to build new icons: Azure V25 zip (arch-center.azureedge.net), GCP zips (services.google.com) unzipped in the scratchpad (see README).
Updated 2026-12-01 (PR diagrams-w2): 104 new AWS explanation diagrams (503 -> 607; screening `tools/diagrams/candidates-2026-12.json`, ~5,050 undiagrammed AWS questions screened, ~2% picked; sources `tools/diagrams/src/w2-a..d.txt`; ANS 30, AIP/SAA 12, DOP/SAP-C03 10, ...). New icons from harmalh/aws-mermaid-icons (EKS, Cloud WAN, CloudWatch Logs, etc.; no AgentCore/DSQL/Model Registry icons: Bedrock/Aurora/SageMaker used). Next (owner 12-01 'AWS 끝나면 다른 벤더도'): non-AWS diagrams: renderer needs per-vendor sprites + group types; icon sets downloaded: Azure Public Service Icons V25 (arch-center.azureedge.net, now allowed; terms: diagrams/training OK), GCP core/category/legacy zips (services.google.com); Databricks/HashiCorp have no icon set: generic shapes. Estimates: GCP ~200-300, Azure ~150-200, DBX ~70-120, HashiCorp ~30-60, Palantir ~0.
Updated 2026-12-01 (PR guide-names): stems/options follow each exam's current guide name for the other renames too: 115 questions in 13 exams (DEA 'Amazon Kinesis Data Firehose' + Q003782 'Amazon Quick'; SAA/AIP 'Amazon Data Firehose' (guides list only 'Amazon Kinesis'); Bedrock Agents Classic (AIF/AIP/MLA-C02, no guide name); DBX-CEA/GAI/DAA back to guide names Genie space(s), Vector Search, AI Gateway, Delta Sharing; GCP ACE/PSE Log Analytics, PDE Q014606; Azure AI-901/AI-103 guardrails). Answers unchanged. Rule now in CLAUDE.md (batch rules) and DATABRICKS.md top. Notes: learn_fetch.py cannot parse PDFs (Databricks/GCP guides: use pdftotext); DBX-MLP guide URL moved (...-exam-guide-august.pdf).
Updated 2026-12-01 (PR mock-multi-section): mock setup picks one or several sections (chips `#mkDomain .sec`, `setupDomains`); several = stratified draw over their weights, full size = their weighted share of a full exam (min 40); `state.domain` 'D1,D3'; bank Mock button and `#mock=X&d=D1,D3` pass the choice. Readiness still counts only whole-exam runs.
Updated 2026-12-01 (PR multi-difficulty, owner): difficulty chips multi-select too (`filt.lv` array, hash `lv=exam,expert`, 'Any' clears); mock opens with 'Exam-level questions only' when only exam-level and/or expert are chosen (`hardOnly`). First tests for the difficulty row (domain_filter_test). In progress: option/stem names follow each exam guide for the other renames (branch guide-names, agent).
Updated 2026-12-01 (PR guide-alignment, owner said yes to all 3): (1) AIF-C01 no longer keys Clarify/Model Monitor/Ground Truth/A2I/Q Business (guide v1.2 dropped them): 12 rewritten to guide concepts (drift checks + CloudWatch, subgroup analysis, SHAP, human-in-the-loop, labeling guidelines, Amazon Quick, Kiro), f43, blind solve 12/12 (closed-keys-2026-12.json still says 'ok' for those 10 AIF ids: superseded). (2) MLA-C02 excludes 39 MLA-C01 shares on Debugger/Role Manager/Clarify/Model Monitor (shares.json; MLA-C02 529 -> 490, all domains above target; T4.1 52 -> ~29). (3) Options use each exam guide's Quick name: DOP/AIP 'Amazon Quick Sight', CLF/AIB/DEA/SAA/AIF 'Amazon Quick', MLA-C02 'AWS Quick', SAP keeps 'Amazon QuickSight' (14 questions; rule in renames `_wording`). Older full blocks for the same ids (CLF f41, DEA f43/f45, SAA f42, AIF f41) are superseded: never re-ingest them. Open: Q003782 stem says 'Quick Sight' (DEA guide 'Amazon Quick'); Q003759 option 'Amazon Data Firehose' vs DEA guide 'Amazon Kinesis Data Firehose'.
Updated 2026-12-01 (PR multi-section, owner): section and task chips select several at once (`filt.d`/`filt.t` arrays; hash `d=D1,D3&t=T1.2`; a task narrows only its own section; 'All' clears; untapping a section drops its tasks; old single links still work). Mock button keeps 'one section only' when exactly one section is chosen, else full exam. Tests in domain_filter_test.
Updated 2026-12-01 (PR closed-and-renames): (1) closed/sunset features keyed for new builds: 98 checked (`cues/closed-keys-2026-12.json`): 15 rewritten (Incident Manager x5, Timestream LiveAnalytics x2, Q Developer->Kiro, Q Business->Amazon Quick x3, DevOps Guru, App Runner->ECS Express Mode, SAP-C03 Model Monitor/Clarify stems now existing users), 22 notes added; all 15 blind-solved. New closed/sunset finds: SageMaker Debugger, Role Manager, Q Developer EOS 2027-04-30 (Kiro), AMS Advanced, DevOps Guru 2026-10-29, App Runner. (2) renames: one wording '<old> (now <current>)' in 229 explanations across AWS/GCP/DBX/Azure (`renames-2026-11.json` `_wording`), 3 options. (3) Q Business closed 2026-06-30 (was 2026-07-31 in 11 explanations). Open owner questions: AIF-C01 guide dropped Clarify/Model Monitor/Ground Truth/A2I/Q Business (rewrite?); MLA-C02 shares of Debugger/Clarify questions (exclude?); exam guides now say 'Amazon Quick Sight'/'Amazon Quick' (align options?).
Updated 2026-12-01 (PR publisher-review, from the publisher's Korean translation pass): QuickSight wording unified: explanations say 'Amazon QuickSight (now AWS Quick Sight, a feature of AWS Quick)' (docs: quick/latest/userguide/what-is.html), options keep 'Amazon QuickSight' (23 explanations, 5 options). Q000765 gp2 math (~3,334 GiB). Closed features no longer keyed for new builds: Q001323 ARC readiness -> Region switch plan evaluation; Q003481/Q003937/Q003802 CloudTrail Lake -> CloudWatch Logs Insights / Athena on trail logs. Checked fine: X-Ray maintenance 2026-02-25, CloudTrail Lake 2026-05-31, ARC readiness 2026-04-30, MXNet image classification/RecordIO still documented, ECS native blue/green wording.
Updated 2026-12-01 (PR gail-gemini-app): GCP-GAIL T2.2 gap closed with 6 Gemini app questions (b18; core vs additional service data handling, history retention 3/18/36 months, Workspace side-panel history, context window, deleted chats kept for review, work-account rules; blind solve 6/6). Gems are being retired (personal 2026-12-17, Workspace 2027-03, education 2027-06; answer 18560919): no Gems keys anywhere in GCP-* (checked). Weak-cue cleanup runs as a daily scheduled task (04:13 KST, max 15 questions, one exam, stops on a usage limit; progress `cues/weak-progress.json`).
Updated 2026-12-01 (PR question-link): every question card has '🔗 Link' (copies `#exam=X&q=Qxxxxxx`); such a link opens that question alone, scrolled into view, with a 'Show all N questions' bar (`filt.q`; cleared by any filter or exam change; unknown id falls back to the whole exam). Tests in domain_filter_test. support.google.com allowed in the environment (owner 12-01; /a/ Admin Help still 403).
Updated 2026-12-01 (PR jsonld): JSON-LD structured data: BreadcrumbList on every static page with crumbs (hubs, guides EN/KO), Article on guides, WebSite on index.html; site_test parses them and ignores ld+json in its no-script rule. Newsletter itself is built in another repo (owner 12-01): only the links live here. No robots.txt: a project site cannot serve one at the host root; sitemap goes through Search Console.
Updated 2026-12-01 (PR share-newsletter): footer 'Weekly newsletter' link (LinkedIn cert-bank weekly; `NEWSLETTER` in build.py + mock.js, same URL in index/study/support) + about paragraph; mock results 'Share your result' panel (LinkedIn share-offsite with the exam hub URL, score line copied to clipboard; native Share… on phones; not shown for unsaved attempts). Google Search Console verification file `googledeb81d9ca504c200.html` (keep it). DVA-C02 now in exams/ Archive (rebuild done).
Updated 2026-11-30 (PR og-cards, for LinkedIn promotion): share cards `assets/og/site.jpg` + one per exam (`tools/site/make_og.py`, Playwright, Inter/JetBrains Mono; no counts, rerun only for new/renamed exams). build.py: every static page gets og:image (hubs their own card, guides keep their cover) + og:site_name + twitter:card; index/study/support got OG tags (study/support also a meta description). site_test checks a card per exam. Promotion ideas given to owner (newsletter link on site, per-exam share links, weekly 'what's new' from data/changes).
Updated 2026-11-30 (PR exams-archive): exams/ list puts exams past `lastDay` in an Archive table (tag 'retired <date>'), hub notice starts 'Retired:'; build-date based (`TODAY`, env `SITE_TODAY` to test); site_test checks the placement. DVA-C02 (lastDay 11-30) needs a rebuild PR on 2026-12-01 (reminder set).
Updated 2026-11-30 (PR visual-pass): layout audit (phone/desktop, light/dark) fixes: KO guides `word-break:keep-all`, guide tables no mid-word breaks, guide practise links one per line (codes nowrap), ENDS/NEW chip badges no taller than chips, exams list same column grid per vendor + unique question total (15,333, was 16,606 with shared counted twice), nbsp before en dash / before ' · 한국어' / orphan link words, footer colour fills short pages (`html:has(.gf)`), blog link no stray '·', mock setup label wraps as one block, dark results bar track, stem no `text-wrap:pretty`, services left-aligned on phones, Bookmarks summary wraps. Left: exams/ list keeps SAP-C02 under AWS with 'last day' tag (static page is date-independent; retired move is JS-only). resume_test 'answered card shown again' flaked once (rerun passed).
Updated 2026-11-30 (PR mock-prev-width): Previous button no longer stretched (PR 185 put the pill first in the bar, so `:first-child` missed; now `[data-act=prev]`). Earlier (PR mock-more-hint, owner: 5th choice hidden under the bottom bar): mock exam shows a pill above the sticky Prev/Flag/Next bar naming choices under it ('More choices: D, E ↓'; tap scrolls the last one above the bar; fade above the bar while any is hidden); exam-view choices tighter (gap 4px, padding 6px). Test in mock_e2e_test (960x620, Q012904). Blog check 11-22: hub 200, every label has posts except PLTR-AWARE (owner: keep BLOG_FROM).
Updated 2026-11-20 (PR spark-recheck): Spark claims re-checked against spark.apache.org (4.3.0 docs) + docs.databricks.com: DBX-DEA/DAA/MLA 82 checked, 3 explanation fixes (DEA e01, MLA e02); DBX-DEP 79 checked, Q010973 option wording (f03) + 2 explanations (e02). Keys unchanged. Lists `cues/spark-recheck-*.json`. Left open: GAIL T2.2 Gemini app/Gems (support.google.com still blocked).
Updated 2026-11-20 (PR pltr-aware-b12): PLTR-AWARE 285 -> 300 (pool target reached; b12 = D1 5, D2 4, D3 6, single answer, blind solve 15/15, 3 explanation fixes by reviewer). `qgen report`: every exam now at or above target.
Updated 2026-11-20 (PR home-intro, owner: 'how the questions are written' wrapped): home intro split into 3 rows in `div.intro#introText` (sentence; 'Exam overviews' vendor chips; 'How the questions are written ->' link); sub and intro end phrases kept whole (`.nw`), sub breaks before 'Unofficial, not exam dumps.'. Phone fold (About this site) unchanged; site_test selector now `header.top .intro`.
Updated 2026-11-20 (PR guide-drift): docs drift applied to guides and study plans (`cues/guide-drift-2026-11.json`): AZ-900 guide EN/KO (TCO calculator retired); SAP-C02 plan (Performance Insights -> CloudWatch Database Insights); CLF/SAP 'AWS Transform MGN', DEA 'AWS Quick Sight', DVA-C03 Lambda Managed Instances 90 min (async/ESM only); closed-to-new-customers note for Clarify/Ground Truth/A2I/Model Monitor in AIF/MLA-C01/MLA-C02/SAP-C03 plans and AIF/MLA-C02/AIB guides EN/KO; GCP-PDE 'Lakehouse', GCP-GAIL 'Managed Service for Apache Spark'; DBX-MLP 'Unity Gateway'; TF-TA004 module source rule by version. Blog link back on (PR 180).
Updated 2026-11-20 (PR support-cta, owner after mesos.watch): gold 'Support' pill with steaming cup in the sticky header of every page (`assets/chrome.css` .gh-support, icon only under 421px, still for reduced motion; build.py adds it to static pages); support.html: warm banner (who makes the site, why a coffee helps), Ko-fi/KakaoPay cards in brand colours with bigger buttons (Ko-fi button #0E6FA3 for AA contrast). Payment links unchanged. Blog Hands-on notes to English: relayed to the publisher session (its 3 live Korean posts).
Updated 2026-11-17 (PR quality-pass): giveaway cues removed from all 103 questions with 2+ cues (lists `tools/qgen/cues/g1-g3.json`; fix files fNN per exam; answers and correct-key counts unchanged; ~20 stems reworded where the answer echoed the stem). Derived `tier` (basic/standard/exam/expert, qgen `tier_of`, stamped) = card badge + bank Difficulty row (`#tierRow`, `&lv=`) + mock 'Exam-level questions only' (tiers exam+expert, needs >= 20; `hard` in state/history; `#mock=X&lv=exam`). Regular mocks mix in exam-level questions: `HARD_SHARE` 0.3 of each domain's share (js/mock.js `mixPick`; unseen-first still wins; owner 2026-11-17). SAA-C03 (branch saa-hard, on top of quality-pass): b11-b12 exam-level 60 + b13-b14 expert 40, all reviewed (blind solve 20/20 both expert batches; 395 -> 495, exam 84, expert 40). Docs drift found by writers: gp3 80,000 IOPS / 2,000 MiB/s, S3 object max 48.8 TiB (PUT still 5 GB), ENA Express across AZs, regional NAT gateways, consistent AZ names for accounts from 2025-11, Standard-IA 30-day lifecycle rule gone from docs -> 3 explanations fixed (SAA e15, ANS e15), 40 others checked fine (`cues/drift-2026-11.json`). SAA-C03 merged (PR 166). Foundational hard layers (PR foundational-hard): CLF-C02 b15+b16, AIF-C01 b14+b15, AZ-900 b12+b13 = 40 exam-level + 20 expert each, all reviewed (blind solve matched every key). Availability notes (closed to new customers, AWS docs wording): SageMaker Clarify/Ground Truth/A2I 19 explanations (MLA-C01 e16, MLA-C02 e01, AIP-C01 e20, AIF-C01 e17); Audit Manager keyed nowhere. Other drift: Audit Manager + Application Discovery Service closed to new customers, QuickSight -> Amazon Quick Sight, Bedrock Agents -> Agents Classic, Lambda Managed Instances 90 min, Azure TCO calculator retired, Functions Consumption legacy (Flex recommended), ARM complete mode deprecated (AZ-305 Q007503 explanation, e01). Regular mocks mix 30% exam-level (PR 167). Owner 2026-11-17 '순서대로 해': hard layers for every live exam in waves of 4 (`batches/HARD-LAYERS.md`), then worst 1-cue questions. Wave 1 DONE (DP-900 b10-11, PLTR-APD b52-53, PLTR-AWARE b10-11, TF-IEP002 b10-11; 40 + 20 each, blind solve 239/240). Wave 2 DONE (TF-TA004 b10-11, VLT-VA003 b10-11, PLTR-DE b54-55, AIB-C01 b20-21; blind solve 238/240, misses were reviewer errors). Wave 3 DONE (AI-901 b10-11, SC-900 b09-10, DBX-MLA b10-11, DBX-DAA b10-11) + PLTR-AIE b54-55 from wave 4. Wave 4 DONE (DBX-ASD b09-10, AZ-305 b11-12, DBX-GAI b09-10). Wave 5 DONE (SCS-C03 b07-08, SOA-C03 b13-14, DBX-MLP b12-13, GCP-GAIL b16-17; all blind solves matched). Drift fixed: aws/ebs snapshot sharing (SCS e16), PI EOL + Logs Essentials class + DX prefix limits (SAP e19, DOP e16, CLF e01, ANS e16), ANS-C01 Q003853 stem (default prefix allocation, f03). 2026-11-17 hit the 5-hour usage limit once; agents resumed with SendMessage. Wave 6 DONE (DBX-DEA b10-11, MLA-C02 b05-06, DOP-C02 b08-09, AIP-C01 b11-12) + GCP-PDE b09-10 from wave 7. Notes: ECS native blue/green exists (8 CodeDeploy-keyed questions checked, fine); ACM expiry events 45/30 days; Bedrock latency-optimized inference Preview; custom-model on-demand deployment for eligible models; BigLake -> Lakehouse (GCP.md). Wave 7 DONE (GCP-CDL b14-15, DVA-C03 b05-06, GCP-ACE b13-14; GCP-PDE in wave 6 PR). Notes: Lambda Managed Instances 90 min only async/ESM (sync 900 s), Lambda 'Event Functions' naming, SDK new retries opt-in; GCP spend caps GA (Gemini API, Agent Platform, Cloud Run, Cloud Run functions), GKE 'No upgrades' exclusion up to 90 days, Cloud SQL export role pages disagree. Wave 8 DONE (GCP-PSE b11-12, AZ-104 b16-17, AI-103 b11-12, DBX-CEA b10-11) + wave 9 DBX-DEP b12-13, GCP-PCA b12-13; SAP-C03 b08-09 in progress. Notes: Azure default outbound off for VNets on API versions after 2026-03-31, inbound NAT pools no new after 2026-11-15 (AZ-104 Q006845 explanation); Spanner eur5/eur6 have non-EU replicas; DBX generated columns page Public Preview, pipelines ForEachBatch sink GA (DBX-DEP Q011036 explanation pending). SAP-C03 b08-09 DONE: hard layers now on every live exam (`batches/HARD-LAYERS.md` all 9 waves). Cue pass 2 DONE (PR cue-pass-2): all 193 strongest 1-cue questions rewritten (`cues/c2-g1..g4.json`; 7 stems changed: Q000670, Q000675, Q003784, Q006733, Q003925, Q007765, Q012418). Docs: Application Migration Service = 'AWS Transform MGN'; Organizations delegation policies reject NotAction/NotResource from 2026-06-30; S3 Lifecycle skips objects < 128 KB by default; EC2 user data runs on first boot only. Cue pass 3 DONE (PR cue-pass-3): 662 questions (A: absolutes in every distractor 430; L: correct 15%+ longer 181; E: stem echo 51; `cues/c3-g01..g14.json`, files fNN 31-44). Remaining ~2,900 1-cue hits are weak (absolutes in about half the distractors, small length gaps): left as is. CLF-C02 Q006089 now keys the AWS Sustainability console (successor of the Customer Carbon Footprint Tool). Renames: options updated in 4 questions (Amazon Data Firehose, Genie Agents), 'Current name:' line in 89 explanations (`batches/*/e90.txt`; GCP keys keep guide names per GCP.md; AWS docs say 'AWS Quick Sight'); GCP's own Vector Search is not renamed. DBX notes: FM API function calling + workspace MCP endpoints Public Preview, endpoint-level AI Gateway config legacy, inference tables may not log 4xx/5xx (use system.ai_gateway.usage). Azure notes in AZURE-status.md (guardrail blocking level wording, Preview PII, Data Zone US-only); Entra ID Governance licensing for access reviews/PIM; Databricks docs moved (metric views under uc-semantics, Genie under genie-agents), alerts UNKNOWN being retired. Docs: Vault docs now 2.x (keys hold for 1.19); 'AWS Quick' in docs vs 'Amazon Quick' in AIB guide; CAF for AI phases Envision/Align/Launch/Scale (guide: experiment). Drift: palantir.com new fetches sometimes 403 (use cache); Terraform 1.15 const vars in module source, plan -generate-config-out Experimental (`cues/drift-terraform-2026-11.json`); Power BI Q&A ends 2027-02; agent worker legacy. Next cue pass: worst 1-cue questions.
Updated 2026-11-17. DEA-C01 hard set (PR dea-hard-set): owner scored 78% on our mock vs 45% on AWS's official Skill Builder set -> b08+b09 = 60 advanced questions (stems 60-90 words, options 15-30, 4 Select THREE with 6 choices; qgen now supports A-F). Readiness targets 85% (90% professional, pass mark +15 for Palantir). Q000351 explanation fixed (DISTSTYLE ALL). CloudTrail Lake closed to new customers 2026-05-31: availability notes in 5 questions. Redshift client-side encryption for COPY/UNLOAD ended after 2026-04-30 (no question keys it). Expert tier (PR dea-expert-set): new difficulty `expert` (red badge), DEA-C01 b10+b11 = 40 questions (90-140-word stems, worked numbers, two-service seams, blind-solve review: b10 20/20, b11 18/20 + fixes). Proposed next (owner to confirm): fix giveaway cues (103 questions with 2+ cues first), re-tier difficulty + filter + 'exam-level' mock mode, hard/expert layers per exam (SAA, CLF, AIF, AZ-900 ...). Design review (design:design-critique skill, PR ui-review-fixes): logo text token on study/support, dark-mode guide tables, amber #85590A (5.4:1), badges .68rem, WCAG target sizes (28px base, 40px touch), static type = app type (16px/24px h1), duplicate nav pills removed (study, support), mock checkbox 18px. 2026-11-17 (PR ux-copy-and-intro): naming = 'Study plan(s)/학습 계획' for the day-by-day feature, 'Guide(s)/가이드' for articles (ux-copy skill); phone intro folds behind 'About this site' when JS is on (exam tabs 371 -> 294px; no-JS/crawlers see it). AWS public sample-question PDFs (d1.awsstatic.com, now allowed) compared with the bank: SAA/CLF/DVA/SOA/SAP/DOP/ANS 71 questions, highest stem overlap 0.40 (same topic, different question) -> no copying; AIF/DEA/MLA/SCS PDFs 403. Skill Builder needs sign-in (skillbuilder.aws allowed, page shows nothing without a user). App pages 760px vs static 1080px column kept on purpose. UI pass (PR ui-chrome): one site chrome on every page = `assets/chrome.css` + same `.gh` header (sticky, `--gh-h`; short labels on phones) and `.gf` footer in index/study/support and build.py pages; exam/day bars and mock bar sit below it (`top: var(--gh-h)`), `cardAtTop` probe offset; IBM Plex now on static pages too (privacy text updated); site_test checks chrome + sticky + nav fit; vendor_tabs_test date-aware (SAP-C02 in Archive since 11-17). Updated 2026-11-13. Blog restored 11-13 (appeal). Owner roles (via publisher): cert-bank = tools + hubs + all 54 guides, no ads, look = calm reference desk (slate/blue, IBM Plex, tables, hub TOC; PR 137); blog = hand-written hands-on engineer posts + AdSense, different look; blog's 3 guides -> summary + link. `BLOG_FROM` stays "" until the publisher says. Guides PR 3 (`site-guides-03`): DEA-C01, GCP-ACE, DBX-DEA EN+KO (fixes: Athena 128 MB rule removed; ACE 50-60 q/2 h, weights approx, D3 ties top weight, Data Access logs 'some BigQuery services'; DBX-DEA +10 unscored, Lakeflow Spark Declarative Pipelines name). Guides PR 4 (`site-guides-04`): TF-TA004, Kinesis vs MSK, SQS/SNS/EventBridge (fixes: TF write-only args sent every operation, health assessments, deprecations; MSK Express brokers; EventBridge new Custom Event Bus vs Classic (retention 1-365 d, event-group FIFO), at-least-once claim dropped). Guides PR 5: RDS/Aurora/DynamoDB, DVA-C03, SAP-C03 (fixes: Performance Insights EOL 2026-07-31 -> CloudWatch Database Insights; adaptive capacity 3,000 RCU/1,000 WCU per partition; DVA-C03 and SAP-C03 guides state no exam time; AWS Batch out of SAP-C03 scope; StackSets target OUs). DVA-C02 notice fixed (C03 registration opened 2026-10-27, official guide); SAP-C03 has 21 tasks (official, = exam-tasks.json). kiro.dev now reachable. Guides PR 6: SOA-C03, MLA-C02, RAG vs fine-tuning (fixes: SOA-C03 no labs/no time, D1 renamed; MLA-C02 beta 85 q/170 min, GA 2027-01-14 all languages; Data Wrangler in Canvas; SageMaker Model Monitor closed to new customers (docs); Bedrock custom-model on-demand deployment for some base models; Foundry IQ preview parts). SOA-C03 D1 renamed to the official name (PR soa-c03-d1-name; publisher told). Open: 18 MLA-C02 questions tag Model Monitor (still valid for existing customers; owner may want a note); Databricks Foundation Model Fine-tuning end of life (AI Runtime). Guides PR 7: GCP-CDL, DP-900, SC-900 (fixes: 50-60 q range, Microsoft publishes no question count, GCP spend cap budgets pause usage, MariaDB/Cosmos DB for PostgreSQL retirement paths, Sentinel leaves Azure portal after 2027-03-31, Cloud Secure Score vs classic). Follow-ups: GCP-CDL explanation 'budgets do not stop spending' predates spend caps (explain batch); SC-900 services tags empty for D1/D4; AZURE.md says MariaDB 'retired' (Learn: retirement path). Guides PR 8: AI-901, DVA-C03 mistakes, Azure mistakes (fixes: Image Analysis 4.0 retires 2028-09-25; Lambda recursive loop detection stops S3 loops after ~16 calls; study guides allow common Preview features; Azure Backup VM RPO min 4 h). Guides PR 9: GCP mistakes, DBX-DAA, DBX-MLA (fixes: two GCP business exams, spend caps; DAA +10 unscored, MV TRIGGER ON UPDATE, remote result cache scope; MLA 48 scored + up to 10 unscored, Feature Views, deploy-code promotion, Hyperopt/AutoML status). Guides PR 10: DBX-GAI, Databricks pipelines, Databricks mistakes (fixes: GAI 33 multi, Genie tool Preview, BGE 512-token window; Auto Loader lists once on first run even with file events, COPY INTO thousands vs millions, pipeline ForEachBatch sinks, continuous-mode expectations; MANAGE excludes SELECT). Guides PR 11: GCP-PCA, GCP-PDE, GCP-GAIL (fixes: official question ranges, approx weights; 99.99% Interconnect also single-metro (4 connections, connection group); Google DR names cold/warm/hot; BI Engine caches, MVs precompute; GAIL bank grounding count 51 not 70; GCP renames in GCP.md). Follow-ups: GCP-PCA Q008935 explanation shows only the two-metro 99.99% topology; GAIL guide has no Gems line (exam guide 2.2 still names Gems; Gems -> skills). Guides PR 12: GCP databases, AZ-305, AI-103 (fixes: Memorystore for Memcached deprecated (no new projects after 2027-02-01, shutdown 2029-01-31); Spanner 100-PU steps; AZ-305 duration rules 100/120 min, Learn access; AI-103 no question count, reasoning params, Foundry IQ preview parts, eval results stored in project). Guides PR 13: Azure SQL options, AIB-C01, AIP-C01 (fixes: recounted SQL stat 32; AIB beta 85 q/170 min, GA guide 130 min, official domain names, compensatory scoring, Amazon Q Business closed to new customers -> Amazon/AWS Quick, RAI dimensions; AIP 65+10, Bedrock share 2/3, hybrid search store support). AIP-C01 D1/D4 and AIB-C01 D2-D4 renamed to the official domain names (publisher told). Guides PR 14: SCS-C03, DOP-C02, SAP-C03 mistakes (fixes: SCS 50+15, all multi = 2 answers, Security Hub CSPM; DOP no C03 announced, Korean DOP-C02 exam retired after 2026-12-31 (aws.amazon.com), CodeDeploy has no EKS platform, drift-aware change sets REVERT_DRIFT; SAP mistakes: SCPs skip service-linked roles, Region-deny NotAction for global services, wrong options aligned with Q ids). Guides PR 15: GCP-PSE, DBX-DEP, DBX-MLP (fixes: PSE 50-60 q, recounted org policy 35/KMS 23, PAM justification optional, Access Approval scope; DEP guide 60 q vs exam page 59 explained, CDF retention, pivot() reason, current names; MLP +10 unscored, Hyperopt runtime, deploy-models wording, data profiling alerts). Guides PR 16: DBX-CEA, DBX-ASD, VLT-VA003 (fixes: CEA unscored + item types, trace stat 68/225, MCP service policies Beta; ASD Spark Connect lazy analysis, repartition(n) not shuffle.partitions, AQE job split; VA003 token stat recounted). Cached CEA exam guide PDF is corrupt (www.databricks.com blocked). Guides PR 17: TF-IEP002, Terraform state vs workspaces, PLTR-DE (fixes: IEP002 is multiple choice, not a lab exam; count-refactor exception, VCS path triggers, -reconfigure; backend block named values, cloud block, S3 lock DeleteObject, project roles; PLTR-DE incremental rules (snapshot inputs, allow_retention), connection types). Guides PR 18 (last): PLTR-AIE, PLTR-APD, PLTR-AWARE (fixes: AIP Chatbot Studio naming, Evals targets, Logic Debugger; no 'Python v2' functions, Automate threshold fires on crossing either direction, OAuth expires_in; AWARE domain split is our assumption). ALL 54 GUIDES PUBLISHED (2026-11-13, PRs 134-156). Follow-ups DONE 2026-11-14 (branch data-fixes-1114): qgen services-only blocks (`@ Qnnnnnn services` + V:); 103 tags AIP Agent Studio -> AIP Chatbot Studio (PLTR-AIE/s01); 14 PLTR questions/explanations renamed (PLTR-AIE f02/e01, PLTR-DE f04); Performance Insights keys -> CloudWatch Database Insights (DVA-C02 f02, SAP-C02 f03, SOA-C03 f02; EOL 2026-07-31); Model Monitor availability notes (AIF-C01 e16, MLA-C01 e15, 25 q); spend caps + single-metro 99.99% explanations (GCP-CDL e01, GCP-ACE e03, GCP-PCA e02); GAIL guide Gems -> skills. Kiro questions re-checked on kiro.dev (2026-11-14): 13 of 14 correct, Q006382 fixed (File Save hook fires on the agent's saves; DVA-C03 f01). Databricks FM fine-tuning EOL: no question depends on it. Empty `services` tags are normal (optional V:), not a defect. Q Business notes already present. Open: site move (PR 1 hubs; then guides); dated checks (SAP-C02 in Archive 11-17; 2027-01 availability/Bedrock; 2027-01-14 MLA-C02 GA).
- **Blog link ON again (owner 2026-11-20):** `BLOG_FROM = "2026-11-20"` (blog restored 11-13, hub /p/exams.html 200 checked). Was: Blogger removed bigdatabreakthroughs.blogspot.com on 11-12 (spam policy; hub 404 checked here); owner appealing (~10 business days). Publisher asked to hide the link: `BLOG_FROM = ""` in index.html (empty = hidden; `support_test` follows it). Re-enable only when the publisher session says the blog is back: set a date, re-check hub + labels. 11-22 label re-check reminder deleted (owner 2026-11-13: not needed).
- **Site move (owner 2026-11-13):** guides + exam hubs move onto cert-bank; hosting stays GitHub Pages (`hyunhp.github.io/cert-bank`), no domain, no ads (donations only). Plan: blogger-publisher `docs/migration-plan.md`.
  PR 1 (`site-hubs`): `tools/site/build.py` -> `exams/` list + 44 hubs (format, weights, briefs from `content/domain-briefs.json` = publisher `content/domains.json` @7b009c4, task links, study order, bank counts, recent changes, tool buttons), about/privacy, sitemap (47 urls), `noindex` on study.html, `tools/site_test.py`. Briefs missing for 9 domains of retiring exams (DVA-C02, MLA-C01, SAP-C02, ANS-C01).
  Guides PR 1 (`site-guides-01`): SAA-C03, CLF-C02, AIF-C01 EN+KO from publisher @f3881bc. Fact check: CLF support plans rewritten (new Business Support+/Enterprise/Unified Operations since Dec 2025; Developer/Business/Enterprise On-Ramp end 2027-01-01, docs.aws.amazon.com awssupport); bank stats in text match (395/325/356, multi 1/12, 1/6). Guides PR 2 (`site-guides-02`): AZ-900, SAA-C03 mistakes, AZ-104 (EN+KO). Fixes: question counts not published (dropped "40–60"), AZ-900 item types (hot area, not "complete the sentence"), AZ-104 Learn access on associate exams (exam-experience page), NSG flow logs retire 2027-09-30 -> VNet flow logs, unverifiable "1 in 20" softened. Renderer now replaces only the blog label <ul> (keeps section prose and annotated items). Next 3: guide-dea-c01-study-plan, guide-gcp-ace-study-plan, guide-dbx-dea-study-plan. Covers keep "Big Data Breakthroughs" (owner 11-13). All 54 guide sources now in `content/guides/` (owner 11-13: only source; publisher's copy frozen); unpublished ones are reachable as raw files but unlinked and not in the sitemap.
  Owner decided 11-13: contact.html = koreanxpodcast@gmail.com (owner's channel address, public on purpose; GitHub issues as the alternative); index.html keeps the bank with a static intro above it (option a), indexable, in the sitemap (49 urls).
- UI + mock pass 2026-11-02/03 DONE (PR 82-99, all merged): level pick opens first exam; vendor tabs + ★ pill; exam picker (level groups, 2 columns on desktop, accordion on phones, folds after a pick; same on study.html); one-line stats; text buttons; `lastDay` ENDS badge (`exam-specs.json` + `LAST_DAY` in index.html, test keeps them equal); mock: sticky Prev/Flag/Next bar, single `Review & finish`, results/review polish, weakest-domain shortcut, perfect-score verdict; draw avoids the last 2 mocks (`aws_qbank_mock_recent_v1`) + crypto shuffle; study quiz result line; number commas; explanation names with a colon repaired (212 lines) + `tools/explain_format_test.py`.
- Mock readiness panel (setup + results): last 3 full exams each timed, in time, >=80% unseen, >= target (80 / 85 pro / pass+10), every domain >=70% per exam. Attempts under 25% answered are not saved (no history, no seen). `x` on Recent attempts removes one.
- Data scope fix 2026-11-03: shared questions keep the primary exam's raw `domainCode`/`taskId`; qgen now stamps `examDomain`/`examTask` in every exam file (`qgen.py stamp`, run by ingest/share), guarded by `tools/data_scope_test.py`. External readers of the raw files must use those two fields (feedback: SAP-C03 D2 and SCS-C03 D4 sets looked off when grouped by raw `domainCode`).
- Change log (owner agreed 2026-11-04): `data/changes/<PR>.json` per data PR via `tools/qgen/changes.py`; message the blogger-publisher session only for `important` entries (rules in CLAUDE.md). Backfilled PR 97 (explanation name fix, 175 entries, none important).
- Blog link (owner delegated 2026-11-04): footer of index.html shows `Practice sets on the blog (external site, may show ads)` from `BLOG_FROM` 2026-11-21 (hub https://bigdatabreakthroughs.blogspot.com/p/exams.html; do not link single posts). Checked 2026-11-04: hub 200, label pages 200 but "No posts" yet, Blogger pages carry AdSense. Reminder set for 2026-11-22: all 34 `/search/label/<EXAM>` pages must list posts; else push `BLOG_FROM` later.
  Checked 2026-11-09: 18 of 43 label pages had posts, 23 empty (AIP-C01, TF-IEP002 gave 503). Publisher answered: first public post per empty label (incl. TF-IEP002) by 2026-11-13 KST, DBX-GAI/DBX-CEA created 11-10/11 (daily cap), so `BLOG_FROM` 2026-11-21 stays. When re-checking on 11-22, a page with `Failed to render gadget 'Blog1'` (theme bug until the owner uploads the fixed theme) means "no answer", not "empty": only the `No posts` marker counts as empty. Re-check scheduled: send_later 2026-11-22 10:00 KST (trig_01Styth7W4e3KLQvch5nmhYJ); it reads exams-index.json, so PLTR-AWARE (44 labels) is included.
- Done 2026-11-09: `ENDS`/`Retired` badge on study.html chips and folded summary (from `lastDay` in exam-specs.json); per-day study quiz result (latest full run, `quiz` in `aws_qbank_study_v1`, shown as `2/2` in the day list); mock per-question time (`times` in the active attempt, seconds on screen, a pause over 10 min counts as 10; results show `s per question`, review shows seconds per question, history has `avgSec`). Open UI ideas: none.
- Session handoff 2026-11-07 (owner /clear): 2026-11-06/07 cycle merged PR 104 (PLTR +175), 105+106 (GCP-PDE bank, guide, glossary), 107+108 (GCP-PSE bank, guide, glossary), 109 (DBX-DEP bank), 117-120 (DBX-MLA, ASD, MLP, GAI, CEA). Open: none; Databricks list covered. Recipe per exam: read official guide, register
  (`exam-specs.json` with `name`/`vendor`/`level`, placed where it should show; new vendor: `_vendors` + `make_og.py` VENDOR_COLOR; `exam-tasks.json`, `tools/qgen/tasks.json` Korean names, vendor doc section, `PLAN.md`; then `build.py` + `make_og.py`), writers in waves of 4, one reviewer per batch, ingest each reviewed
  batch BEFORE the next review starts, `check --siblings`, full tests, PR, `changes.py <PR>`, ask owner, merge, message publisher for `important` entries. Check a reviewer's deletion against the docs before accepting it.
  Flaky tests seen once each (rerun passed): `mock_e2e_test` "review option entries in shown order", `resume_test` "answered card shown again"; `study_test` raced the exam summary render (fixed 2026-11-06).
  Network: `www.palantir.com`, `spark.apache.org` allowed 2026-11-06; `support.google.com` still blocked (GCP retake rules, PSE T1.3 settings); learn/certification.palantir.com 403 (site side).
- Done 2026-11-12: PLTR-AWARE (PR 129 merged, publisher messaged: exam-added, new blog label PLTR-AWARE) (Palantir Foundry Aware, foundation) registered from the course pages the owner copied (learn/certification.palantir.com 403 here; notes `tools/qgen/PALANTIR-AWARE.md`): 60 MC, 120 min, open book, retakes, free, pass mark unpublished (`passMarkUnpublished`), 3 domains = course sections, equal weights. Bank 225 in b01-b09 from PLAN.md, each reviewed (~40 fixes, mostly replacing overlaps with published b0x and PLTR-DE/APD/AIE). Study guide 12 days (D1 4, D2 4, D3 3, final), 3 writers + 3 docs reviewers (~30 fixes); 18 existing glossary terms tagged. Docs renames: agent worker legacy, direct-connection sources now "Foundry worker"; AIP Agent Studio -> "AIP Chatbot Studio", AIP Agents -> "AIP Chatbots"; Map widget legacy; Beta kept out of keys: AIP Logic staged writes, relevant-chunks document context.
- Done 2026-11-09: Archive tab (owner request: retired exams are hidden, never deleted). An exam whose `lastDay` (exam-specs.json / `LAST_DAY` in index.html) has passed moves by itself from its vendor tab to the `Archive` tab (question bank, study.html; mock setup lists them in an `Archive` optgroup); links, bookmarks, stats and `Retired` badge keep working; `vendor_tabs_test` fakes the date. So no manual "hide SAP-C02 / DVA-C02 / ANS-C01 / MLA-C01" step is left: they move on 2026-11-17, 12-01, 2027-01-01, 2027-01-15. Network opened 2026-11-09: `gemini.google`, `mlflow.org`. Verified: Spark `unionByName(allowMissingColumns)`, `DataFrame.summary` quartiles, `spark.default.parallelism` (RDD) all match spark.apache.org; MLflow `log_model(name=...)` and `search_runs` default order (`start_time DESC`) match mlflow.org. Gemini app: Gems are being replaced by "skills" (Gems support ends Nov 2026 personal, Mar 2027 Workspace business, Jun 2027 education), the GAIL bank has no Gems question, so the old T2.2 gap is closed on purpose (do not key Gems).
- Done 2026-11-08: DBX-MLA (Machine Learning Associate, guide text dated 2025-03-01 but file name 2026-08) bank: 240 questions in b01-b09 from PLAN.md, 15% multi-answer (the guide lists multiple-selection), each reviewed (about 55 fixes/replacements as duplicates of MLA-C01/C02/DEA/DAA or for legacy/Preview features). Facts: open-source Hyperopt is unmaintained and not in ML Runtime after 16.4 LTS (T3.5 keys Optuna/Ray Tune, Hyperopt only as legacy distractor); AutoML is documented but removed from ML Runtime 18.0 (stems say "a runtime that includes AutoML"); Feature Store docs recommend Feature Views, feature tables remain (workspace feature store and workspace model registry legacy); `dbutils.data.summarize` is Public Preview (never keyed); `ai_query` batch inference, inference tables and real-time mode not keyed; Delta Live Tables is now Lakeflow Spark Declarative Pipelines and the docs have no model-inference page, so T4.4 keys Structured Streaming + spark_udf. Unverified on docs (mlflow.org blocked): `log_model(name=...)` MLflow 3 argument, `search_runs` default ordering. Study guide DONE 2026-11-08: 19 days (D1 7, D2 4, D3 5, D4 2, final), 4 writers + 4 docs reviewers (about 37 fixes, e.g. TargetEncoder is an Estimator, CrossValidator has no stratified folds, UC model privileges EXECUTE/CREATE MODEL, publish prerequisites for online tables) + day 19 consistency pass; glossary +10 `dbx-*` terms, 22 tagged (Sonnet-reviewed).
- Done 2026-11-08: four more Databricks exams (PR 120 merged; publisher messaged: 4 exam-added + GAI Q012218 rewrite, which `changes.py` did not mark important), each with bank + study guide + glossary (all reviewed): DBX-ASD Apache Spark Developer Associate (225 q, 17 days, +11 `spark-*` terms), DBX-MLP Machine Learning Professional (295 q, 19 days, +12), DBX-GAI Generative AI Engineer Associate (225 q, 19 days, +11, ~15% multi-answer), DBX-CEA Context Engineer Associate (225 q, 16 days, +11 `ce-*`/`dbx-*`, ~15% multi-answer). Registered from the Aug-2026 guides (MLP guide 2025-09-30, GAI 2026-03-18, CEA 2026-07-29, ASD 2026-10-08). Facts: Hyperopt legacy; AutoML gone from ML Runtime 18.0; Vector Search is now Databricks AI Search; AI Gateway is Unity Gateway; Genie spaces are Genie Agents; only the Genie One MCP server is GA; Knowledge Assistant/Supervisor Agent Legacy, Information Extraction Legacy+Beta; MLflow Prompt Registry, production monitoring, AI Search full-text, ai_prep_search etc. Beta; `set_retriever_schema` is legacy (GAI Q012218 rewritten in place, f01, important change). CEA concepts (compaction, progressive disclosure, failure modes, multi-agent design) are exam-guide vocabulary, not Databricks docs: G: says so. Process lessons: reviewers replaced ~35% of writer questions as duplicates, so ingest each reviewed batch before the next review; docs pages for agent memory subpages 404 (use stateful-agents); mlflow.org blocked (nested runs, log_figure, search_runs ordering unverifiable).
- Done 2026-11-07: DBX-DAA (Data Analyst Associate, guide of 2026-10-08) bank: 225 questions in b01-b09 from PLAN.md, single answer, each reviewed (about 60 questions replaced as duplicates of DEA/DEP/DAA or for Preview/Beta; facts: Delta Sharing is "OpenSharing" in docs, Genie spaces are "Genie Agents", Genie Code = former Databricks Assistant, Query Insights = docs "Query performance insights"). Kept out of keys (Preview/Beta): custom (Vega-Lite) visualization, Genie Ontology, PostgreSQL Lakeflow Connect connector, metric view relationships, unique constraints, VACUUM lite, ABAC DENY/metastore policies, fine-grained INSERT/UPDATE/DELETE privileges. Data vault has no Databricks docs page (G: says so). Slash-command names for Genie Code and Genie channel apps (Slack/Teams) have no fetchable docs page, so no question names them. Study guide DONE 2026-11-08: 17 days (D1 1, D2 1, D3 1, D4 4, D5 2, D6 3, D7 2, D8 1, D9 1, final), 4 writers + 4 docs reviewers (about 25 fixes, e.g. NUMERIC is valid in federated casts, foreign catalogs are read-only, wrong embedding key); glossary +11 `dbx-*` terms, 19 tagged (Sonnet-reviewed).
- Done 2026-11-07: DBX-DEP (Data Engineer Professional, guide of 2026-10-09) bank (PR 109) + study guide (25 days, D1 6, D2 3, D3 3, D4 3, D5 3, D6/D7 2, D8 3, D9 1, final; 4 writers + 4 Learn reviewers, ~40 fixes) + glossary (+12 `dbx-*` terms, 16 tagged, Sonnet-reviewed) + README row. Bank: 300 questions, single answer, each reviewed;
  Preview/Beta kept out of keys: MySQL and PostgreSQL Lakeflow Connect connectors, Metric Views "relationships", ABAC on views/metastore/DENY, many system tables (audit, pipeline_events, predictive optimization history),
  Python SDK, direct deployment engine, VACUUM LITE, unique constraints. The exam page (59 q, 10 sections) disagrees with the guide (60 q, 9 sections): the bank follows the guide.
  Study-guide facts: Lakeflow system-table retention "about a year" (overview says 395 days, jobs page 365); preimage/postimage CDF dedup is a common pattern, not a documented rule.
  Docs renames: Agent Studio -> "AIP Chatbot Studio"; Dataplex Universal Catalog -> "Knowledge Catalog"; Analytics Hub -> "BigQuery sharing"; Dataproc -> "Managed Service for Apache Spark";
  Composer -> "Managed Service for Apache Airflow"; Log Analytics -> "Observability Analytics"; legacy org-policy constraints have `compute.managed.*` names (notes in `tools/qgen/GCP.md`;
  keys use the guide names). PSE T1.3 (password, session and 2-step verification policy) is documented only on support.google.com (blocked here): the bank keeps to architecture-doc facts.
  Preview or tier-bound and kept out of keys: SCC Enterprise tier is deprecated, Binary Authorization continuous validation, Assured Workloads workload updates, EKM zero-downtime migration.
  Next: (Databricks list covered; platform administrator accreditation is not an exam) (was: ML Professional, GenAI Engineer Associate, Context Engineering Associate). Gemini app gap closed 2026-12-01 (b18; Gems retired, not keyed); Gemini Cloud Assist is
  private preview (noted in PCA); Spark claims re-checked 2026-11-20 (PR spark-recheck).
- Done this cycle (all merged): Google Cloud vendor + GCP-ACE bank and study guide; GCP-GAIL bank and study guide; GCP-CDL bank and study guide; MLA-C02 study guide; AI-901, AI-103, AZ-305, SC-900, DP-900 banks, study guides and glossary terms; Resume button;
  docs cache + `qgen check --siblings` + PLAN.md workflow; tech-debt pass.
- Next: Microsoft list is covered for now (AI-500 has no skills list yet, AZ-401 is beta). www.databricks.com is still
  blocked; learn.palantir.com / certification.palantir.com answer 403 (site side). Google Cloud exam pages, guide PDFs
  (services.google.com) and docs.cloud.google.com are reachable.
- Working style the owner asked for: merge reviewed work once all tests pass (merge permission rule is set), then
  report; start question writers in waves of about 4 (a 5-hour usage limit stopped 10 parallel writers once); reviewers
  start as each writer finishes; Sonnet for glossary/format checks; reports short.
- Token baseline: with the cache/PLAN workflow reviewers use ~50-75k tokens per batch (90-160k before), writers ~75-110k.

## AWS exam versions (checked 2026-10-27)
Notices live in `data/exam-specs.json` ("update"), shown above the section filters and in mock setup.
- SAP-C02 -> SAP-C03: DONE 2026-10-27 from the official guide (docs.aws.amazon.com, 2026-10-27): 5 domains
  25/25/15/15/20, 21 tasks, 65 scored + 10 unscored, passing 720 (time not in the guide; 180 min assumed).
  All 396 SAP-C02 questions classified against the C03 skills: 388 shared with their new task (shares.json "tasks"
  rule, data/exam-shared-tasks.json), 8 excluded (Service Catalog, Migration Hub, Snowball Edge, VMware Cloud on
  AWS, Well-Architected Tool). 13 updated in SAP-C02/f02 (AWS Transform MGN, Security Hub CSPM, re-keyed discovery
  and AWS Batch questions). 120 new in batches/SAP-C03/b01-b06 (AI/ML integration, responsible AI and post-quantum,
  AI cost/evaluation/monitoring, and every skill that had no question), each reviewed and deduplicated across
  batches. Pool 508, then 505 (2026-10-29: the 3 Migration Evaluator questions excluded, see section 1), now 509. SAP-C03 study guide DONE 2026-10-29 (38 days, below). Closed: SAP-C02 moved to the Archive tab by itself after 2026-11-16 (isRetired; exams/ list rebuilt).
  Bedrock Guardrails org-level enforcement (AWS Organizations Bedrock policy, GA 2026-04): DONE 2026-10-29, 4 questions
  in batches/SAP-C03/b07 (Q006460-Q006463: per-Region management-account guardrail + version + resource policy, member
  ApplyGuardrail permission, declarative-policy inheritance, model exclusions and selective guarding), reviewed. Pool 509.
- DVA-C02 -> DVA-C03: DONE 2026-10-27 from the official guide (docs.aws.amazon.com, developer-associate-03, 2026-10-27):
  same 4 domains 30/26/22/22, 12 tasks (new T2.3 AI service security; C02 T2.3 merged into T2.2, T3.2+T3.3 into
  T3.2, T3.4 became T3.3), 50 scored + 15 unscored, passing 720 (time not in the guide; 130 min assumed). Last C02 day
  2026-11-30; C03 exam and registration from 2026-12-01. All 395 DVA-C02 questions classified: 390 shared with their
  C03 task (shares.json "tasks"), 5 excluded (Amazon Q Developer, CodeGuru Profiler, App Runner: not in the C03
  in-scope list). 80 new in batches/DVA-C03/b01-b04 (AI service security; Kiro and Bedrock integration; AI tools for
  tests, CI/CD, troubleshooting and optimization; container builds/deploys, signed URLs, probes, alerts), each
  reviewed and deduplicated across batches. Pool 470. Kiro facts checked only via raw.githubusercontent.com
  (kirodotdev README/demo repo): kiro.dev and aws.amazon.com are blocked here; Kiro questions re-checked 2026-11-14 (Q006382 fixed). DVA-C03 study guide DONE 2026-10-29 (30 days, below). Closed: DVA-C02 moved to the Archive tab by itself on 2026-12-01 (exams/ rebuilt in PR 190).
- MLA-C01 -> MLA-C02: DONE 2026-10-23. MLA-C02 registered (same four domains, 28/24/24/24; same twelve tasks, so
  `tasksFrom: MLA-C01`); `tools/qgen/shares.json` shares 389 MLA-C01 questions (6 excluded: SageMaker Neo / model
  compression, removed in C02) and 80 new GenAI questions in batches/MLA-C02/b01-b04 (vector stores and RAG data,
  FM selection/customization/evaluation, FM deployment/agents/CI-CD, FM monitoring/cost/guardrails), each reviewed.
  Task titles came from AWS's C01/C02 comparison page via secondary sources: re-check against the GA guide (2027-01-14)
  and then drop MLA-C01 from the site.
  MLA-C02 study guide DONE 2026-10-30: 35 days (C01's 28 adapted: Data Wrangler now in SageMaker Canvas, Ground Truth
  workforces, C02 weights/65 questions; +7 gen-AI days: RAG data, FM choice/customization, FM evaluation, FM deploy/agents,
  FM CI/CD, FM monitoring/cost, securing gen AI), 3 writers + 3 reviewers (about 18 fixes); glossary +6, 41 terms tagged.
  Built from the reviewed bank and C01, not the official guide: re-check at GA (2027-01-14).
  Continued pre-training (2026-10-30): Bedrock's customization page lists only supervised/reinforcement fine-tuning and
  distillation (doc-history shows no removal; Nova and HyperPod still document it). Only 2 of ~30 mentions keyed it:
  AIF-C01 Q002492 (f02) and MLA-C02 Q006184 (f01) now key the service-neutral technique; the rest are distractors. Re-check Bedrock docs ~2027-01.
- ANS-C01: retires 2026-12-31, no successor. Keep the bank (credentials stay valid 3 years); consider hiding it later.
- No change found for CLF-C02, AIF-C01, AIB-C01 (new, beta from 2026-09-29), SAA-C03, DEA-C01, SOA-C03, DOP-C02,
  AIP-C01, SCS-C03 (only three language versions end 2026-12-31).


- `support.html` live with KakaoPay (domestic; QR on computers, app link on phones, `tools/support_test.py`), merged in PR #9/#11; repo Sponsor button via `.github/FUNDING.yml` -> support.html. Ko-fi (international, PayPal payout) live 2026-10-27: https://ko-fi.com/hyunhopark.
- Toss ID (toss.me) closed 2024-08-01; KakaoBank has no receive link; Naver Pay dropped (owner, 2026-10-22).
- No ads (owner decision 2026-10-22: AdSense considered and dropped; the support page and README promise "no ads").

## Study guide (started 2026-10-22) — terse handoff
- SAP-C03 (38 days, 5 domains) and DVA-C03 (30 days) — DONE 2026-10-29. Plans cover every skill of the official C03
  guides (docs.aws.amazon.com, read 2026-10-29); five writers drew on the reviewed C03 batches and the C02 guides, then
  four independent reviewers checked each claim against docs.aws.amazon.com (35 fixes, e.g. Migration Evaluator ->
  AWS Transform assessment, Aurora Serverless v2 scales to 0 ACU, Cognito email MFA). Glossary tags extended (SAP-C03
  37 terms, DVA-C03 27). C02 guides left unchanged.
Rules/design: `tools/study/README.md`. Private owner notes (routines, artifact links): owner's private doc "cert-bank 학습 가이드 이관 인계 메모" (source of truth) + local copy `.handoff/SESSION.md`
(git-ignored, local only; ask owner if missing).
Phases:
- P1 data `data/study/<EXAM>.json` 12 exams/349 days — DONE (main, PR #1).
- P1.5 retired-service review — DONE. Also fixed: Firehose name, Cognito refresh token not JWT, CMK name,
  FIS name, DNSSEC KSK (KMS us-east-1, no CloudHSM), DX MTU (priv 9001/transit 8500/VPN 1446), Entra ID,
  Bedrock InvokeModel = CloudTrail management event.
- P2 `study.html` + `js/study.js` — DONE (main). No timeline (owner dropped it). Progress via `StudyStore` only.
- P3 glossary popovers + level tabs + default exam — DONE (main, PR #2). 233 terms; owner wants fewer-but-useful
  marks (a "≥1 mark every day" pass was tried and reverted: weak/basic terms).
- CLF-C02 (Cloud Practitioner) 14-day guide — DONE (main, PR #2), independently fact-checked.
- CLF-C02 question bank 2026-10-23: exam registered in exam-specs/tasks; 325/325 questions in b01-b14 (each batch
  written by its own writer and independently fact-checked before ingest; reviewers replaced ~15 near-duplicates and
  fixed e.g. the AWS CAF phases: Envision, Align, Launch, Scale). Pool complete; add more only for new topics.
  Support plans are mid-change (new plans Dec 2025; Developer/Business/Enterprise On-Ramp end 2027-01-01): keep
  plan-tier claims out of keyed answers until the old plans are gone.
- Palantir study guides PLTR-DE/AIE/APD (17 days: 2 per domain + final) — DONE 2026-10-22, built only from the
  reviewed PLTR bank + PALANTIR.md facts, independently reviewed. Study page and question bank both use
  vendor tabs → level segments → named exam chips; question bank section filters sit in a shaded panel.
- 2026-10-22 polish (PR #5, #6): level segment always shown (Palantir shows "Associate"; Specialist is hands-on,
  out of scope); study-guide link text vendor-neutral; README rewritten user-facing in EN (README.md) + KO
  (README.ko.md) with a Ctrl/Cmd-click tip (GitHub strips target=_blank, so links can't force a new tab).
- Nothing open in this section (P5 backend dropped by the owner on 2026-10-22: not planned).
- Kendra/Q Business availability notes on 19 AIB/AIF/AIP questions — DONE (explain batches AIF-C01/e14, AIP-C01/e16).
- P4 cutover — DONE 2026-10-22: old 9am progress routine deleted; new routine "학습 가이드 리마인드" weekdays 06:50 KST
  (13 exam links incl. CLF-C02; Gmail connector attached by owner); 26 old artifacts deleted.
- Rulesets for main: set up by owner 2026-10-22 (PR required). Work on a branch, open a PR, merge via API.
- P5 backend (Cognito OTP, API GW/Lambda/DynamoDB, Scheduler, SES): dropped 2026-10-22, not planned; the design
  notes in `tools/study/README.md` stay for reference only.
Test noise fixed 2026-10-22: `bookmark_backup_test` "toast shown" (the test read the toast after it had gone; now
records toasts as they appear) and `diagrams/check.py` (5 layout errors fixed in `tools/diagrams/src`). All suites
should pass; a failure is real. Playwright here: `pip install playwright==1.56.0` (matches /opt/pw-browsers chromium-1194).

## Microsoft Azure (started 2026-10-29)
Owner chose Azure as the third vendor (2026-10-29); learn.microsoft.com is allowed in the environment's network
settings. Rules and checked facts: `tools/qgen/AZURE.md`. AZ-900 registered (vendor `azure`, 3 domains, weights are
the midpoints of the published ranges, 45 questions assumed). Pilot DONE 2026-10-29: 60 questions (b01-b03, 20 per
domain, 9 multi-answer), each batch reviewed against Learn (17 fixes, incl. 3 near-duplicates across batches rewritten).
Note: the AZ-900 Learn training unit still says region pairs fail over automatically; the reliability docs say they
do not, and the bank follows the reliability docs (AZURE.md).
AZ-900 at target DONE 2026-10-29: 225 questions (b01-b11, 35 multi-answer, every task 18-22). b04-b11 (165) were
written in parallel by subtopic and each independently reviewed against Learn; reviewers replaced ~25 near-duplicates
of published or sibling questions and simplified over-deep ones to fundamentals level. Lesson: parallel writers in the
same task drift into the same scenarios (Spot for rendering, month-end scale-up); ingest reviewed batches as they
finish and tell the remaining reviewers what was just published.
AZ-900 study guide DONE 2026-10-29: 14 days (D1 3, D2 6, D3 4, final), two writers + independent Learn review
(10 fixes). Glossary: only 8 vendor-neutral terms tagged AZ-900; most existing definitions name AWS services, so
Azure-specific terms (resource group, management group, Azure RBAC, Microsoft Entra ID ...) still need drafting + review.
AZ-104 DONE 2026-10-29: registered (5 domains, midpoint weights, 50 questions assumed, 100 min), 250 questions in
b01-b15 (one batch per skill group so parallel writers could not collide; each independently reviewed against Learn, ~110
fixes incl. 3 wrong keys and ~15 cross-batch duplicates), study guide 32 days. Five explanations had markdown tables
(converted, e01; qgen check now rejects tables); ``` fences now render as code blocks (29 older DVA explanations used them).
Azure glossary: 36 Azure terms (az-* ids, separate from the AWS-worded entries). 2026-10-29: +20 for AZ-104 (NSG, peering,
SAS, private/service endpoints, LRS..GZRS, service tags, UDR, Recovery Services vault, KQL, scale/availability sets, Bicep,
Bastion, DCR, SSPR, Key Vault, gateway transit, private DNS zone, ExpressRoute; 7 also tagged AZ-900), Learn-reviewed
(7 fixes). AZ-104 now 38 tagged terms (31 of 32 days marked), AZ-900 31.
Next Azure exams (checked on Learn 2026-10-29; every guide says "A score of 700 or greater is required to pass"):
- Retired: AI-102 (2026-06-30, successor AI-103), AI-900 (2026-06-30, successor AI-901), AZ-204 (2026-07-31) and
  AZ-500 (certification retired 2026-08-31); Learn names no successor for AZ-204/AZ-500 (the retirement posts are on
  techcommunity.microsoft.com, blocked here).
- Live: AI-901 Azure AI Fundamentals (skills as of 2026-04-15; AI concepts 40-45%, Microsoft Foundry solutions 55-60%;
  45 min per the exam-duration page); AI-103 Developing AI Apps and Agents on Azure (2026-04-16; 5 domains, 120 min,
  interactive items); AZ-305 (2026-04-17; 4 domains, requires AZ-104, case studies); DP-900 (2026-07-21, 45 min);
  SC-900 (2026-10-21, 45 min). New: AI-500 multi-agent expert (no skills list yet), AZ-401 agentic DevOps (beta).
- Recommended order: AI-901 (pairs with AIF-C01, no labs), then AI-103 (pairs with AIP-C01/MLA-C02), then AZ-305
  or SC-900/DP-900.
AI-901 DONE 2026-10-29: registered (2 domains, midpoint weights 42.5/57.5, 45 questions assumed, 45 min), 225 questions in
b01-b09 (one batch per skill group or half of one, 38 multi-answer), each independently reviewed against Learn (~110 fixes:
~20 near-duplicates across batches, fundamentals depth for SDK/API trivia in b07-b09, preview paths replaced by GA ones,
e.g. gpt-audio chat completions -> gpt-realtime). Reviewed batches were ingested as they finished and later reviewers
were told what had just been published, which caught most cross-batch overlap. AI-901 study guide DONE 2026-10-30: 13 days (D1 5, D2 7, final), two writers +
two independent Learn reviewers (17 fixes); glossary +10 terms (few-shot, fine-tuning, multimodal, system message, SLM,
transformer, SSML, DefaultAzureCredential, NER, OCR; Learn-reviewed) and 16 vendor-neutral/az-* terms tagged AI-901. Foundry changes fast (agents classic retire 2027-03-31, Azure Language legacy features 2029-03-31, Language
Studio 2027-03-20, Image Analysis/Custom Vision 2028-09-25), re-check with section 1.
AI-103 DONE 2026-10-30: registered (5 domains, midpoint weights, 50 questions assumed, 120 min), 243 questions in b01-b10
(every domain at its target; 39 multi-answer), each batch independently reviewed against Learn (~100 fixes, ~25 cross-batch
overlaps replaced as batches were ingested one by one). Facts found: Azure OpenAI On Your Data retired 2026-10-14 (Foundry
IQ knowledge base or classic RAG instead); Foundry portal workflows retire 2026-12-01 (Microsoft Agent Framework);
Connected Agents gone from the new Agent Service (a2a tool v1.0 GA); Sora 2 video is preview, no GA video model (2 stems
say so); Memory, agent guardrails, many agent evaluators, agent Monitor tab metrics are preview; sku capacity units per TPM
differ by model. AI-103 study guide DONE 2026-10-30: 20 days (D1 5, D2 6, D3 3, D4 2, D5 3, final), two writers +
two Learn reviewers (22 fixes); glossary +9 Azure terms (RRF, semantic ranker, TPM/RPM, Application Insights, skillset, A2A,
NMT, WER, Content Credentials; reviewed with Sonnet) and 28 existing terms tagged AI-103.
AZ-305 DONE 2026-10-30: registered (4 domains, midpoint weights, 50 questions assumed, 100 min assumed, new `expert`
level segment), 251 questions in b01-b10 written from PLAN.md (topics owned per batch) and reviewed (19 fixes; no
cross-batch overlaps thanks to PLAN.md and `qgen check --siblings`). Reviewers used ~50-75k tokens per batch vs 90-160k
before the token-savings changes. AZ-305 study guide DONE 2026-10-30: 22 days (D1 6, D2 5, D3 4, D4 6, final), two
writers + two Learn reviewers (16 fixes); glossary +9 Azure terms (DTU/vCore, Hyperscale, failover group, RU/s, PIM,
Managed HSM, Virtual WAN, Cloud Adoption Framework, Global Reach; Sonnet-reviewed) and 32 existing terms tagged AZ-305.
SC-900 DONE 2026-10-30: registered (4 domains, midpoint weights, 45 questions, 45 min), 225 questions in b01-b08 from
PLAN.md, reviewed (30 fixes, 0 cross-batch overlaps; e.g. retired "approved client app" grant, eDiscovery (Standard/Premium)
classic retired 2025-08-31, Sentinel moving to the Defender portal after 2027-03-31 kept out of keys). Writers were
started in waves of 4 to stay under the usage limit. SC-900 study guide DONE 2026-10-30: 14 days (D1 2, D2 4, D3 5, D4 2, final), two
writers + two Learn reviewers (15 fixes); glossary +10 Azure terms (SIEM/SOAR, Zero Trust, CSPM/CWPP, CASB, XDR/EDR, DLP,
sensitivity label, federation, FIDO2/passkey, SSO; Sonnet-reviewed) and 16 existing terms tagged SC-900.
DP-900 DONE 2026-10-30: registered, 225 questions in b01-b09 from PLAN.md, reviewed (about 25 fixes, 0 cross-batch
overlaps). Learn facts kept out of keys: Cosmos DB for PostgreSQL on a retirement path (5 APIs taught), Synapse dropped
from the DP-900 module (Fabric + Databricks), Q&A visual retires 2027-02, preview Fabric features; "Azure Data Lake
Storage" (no Gen2) and "Azure DocumentDB" (vCore MongoDB) names as on Learn.
DP-900 study guide DONE 2026-10-30: 14 days (D1 4, D2 3, D3 2, D4 4, final), two writers + two Learn reviewers (about 15
fixes: ORC dropped, SELECT is DML, Session "most widely used" not default, no item-type claims); glossary +10 Azure terms
(normalization, foreign key, DDL/DML, Delta Lake, OneLake, hierarchical namespace, consistency levels, DAX, DirectQuery,
eventstream; Sonnet-reviewed) and acid, star-schema tagged DP-900.

## Google Cloud (started 2026-10-30)
Rules and facts: `tools/qgen/GCP.md`. Vendor `gcp` (tab "Google Cloud"); exams have no codes, so this bank uses `GCP-`.
`exam-specs.json` `passMarkUnpublished: true` (Google publishes no pass mark): the mock says so and aims at 80%.
GCP-ACE DONE 2026-10-30: Associate Cloud Engineer, guide read 2026-10-30 (4 sections ~20/30/30/20%, 12 tasks; 2 h;
50-60 questions, 55 assumed), 250 questions in b01-b11 from PLAN.md, each reviewed (about 40 fixes, e.g. Rapid storage
class, spend cap budgets, VPC Flow Logs now records dropped traffic, Extended release channel, Helm charts as OCI in
Docker-format repos). Docs changes kept out of keys or reflected: Admin/Writer/Reader are the basic roles and
Owner/Editor/Viewer are "legacy basic roles" (f01/e01 fixed 4 earlier questions), Log Analytics is now Observability
Analytics, `gcloud run deploy --function` for Cloud Run functions, Deployment Manager end of support 2026-03-31.
`learn_fetch.py` fix: a stray end tag no longer closes `<main>` (Google docs pages were cut off at tab panels).
GCP-ACE study guide DONE 2026-10-30: 22 days (D1 4, D2 8, D3 7, D4 2, final), three writers + three reviewers (about 25
fixes, e.g. G2 custom machine types, OS Login roles on project/instance, Cloud NGFW implied actions, Cloud TPU API
deprecated, 24 h metric-absence limit); retake waiting periods left out (support.google.com is blocked). Glossary +11
`gcp-*` terms (Sonnet-reviewed). e02 fixed Q008135 (G2 custom types). Study page vendor tabs use the "GCP" short name
on phones like the question bank.

GCP-GAIL bank DONE 2026-10-30: Generative AI Leader (foundational, business-level; 90 min, 50-60 questions, 55 assumed;
D1 30 / D2 35 / D3 20 / D4 15; pass mark not published), 226 questions in b01-b13 from PLAN.md, each reviewed (about 60
fixes). Docs facts kept out of keys or reflected: Video Intelligence API deprecated (shutdown 2027-09-14) so a Gemini
model is the answer; Customer Engagement Suite is now "Gemini Enterprise for Customer Experience" and Dialogflow CX
evolved into CX Agent Studio (questions use the guide's names, G: mentions the new ones); Model Monitoring v2 and several
SCC AI features are Preview (not keyed); SAIF pages unreachable so SAIF questions stay at purpose level; diffusion,
structured/unstructured and labeled/unlabeled data use generally accepted definitions; "extensions" and "plugins" are not
defined on reachable pages. Gap: Gemini app and Gems (T2.2), see Now.
GCP-GAIL study guide DONE 2026-10-30: 15 days (D1 4, D2 5, D3 3, D4 2, final), two writers + two reviewers (about 30 fixes,
e.g. Veo list has no video editing, Model Monitoring v1 only, SAIF at purpose level, no AI Protection vulnerability claim,
Video Intelligence deprecated); retake waiting periods left out (support.google.com blocked). Glossary +13 `gcp-*` terms
(Sonnet-reviewed) and 11 existing terms tagged GCP-GAIL.

GCP-CDL bank DONE 2026-10-30: Cloud Digital Leader (foundational, business-level; new version live 2026-08-12; 90 min,
50-60 questions, 55 assumed; D1-D5 18% each, D6 10%; pass mark not published), 226 questions in b01-b11 from PLAN.md, each
reviewed (about 55 fixes). Docs facts reflected: guide labels replatform "move and improve" while Google's migration docs
say "lift and optimize" (questions describe the action, same answer under both labels); GKE Enterprise has no reachable
definition page (no "formerly Anthos" claim); "compliance resource manager" matches no Google page (the question keys the
Compliance resource center); Looker/BigQuery/Pub/Sub/Dataflow claims softened to what pages say; first-/second-/third-party
data, supply-chain stages, golden signals, CapEx/OpEx, SLI/SLO/SLA use generally accepted definitions, stated in G:.

GCP-CDL study guide DONE 2026-10-30: 15 days (D1 3, D2 3, D3 2, D4 3, D5 2, D6 1, final), three writers + three reviewers
(about 12 fixes: Cloud SQL engines, GPU/TPU wording, budgets do not stop resources by themselves, distractor lengths);
glossary +8 `gcp-*` terms (zero trust, Iceberg, Spark, GDPR/CCPA, API styles, VPN, digital sovereignty, Mandiant), 11 existing tagged.
New: `.claude/skills/md-summary` (markdown notes as compressed key summaries, referenced in CLAUDE.md).

Google Cloud top-up 2026-10-30: GAIL +48 (b14-b15) = 274, CDL +52 (b12-b13) = 278, ACE +25 (b12) = 275, all reviewed
(~13 fixes; ACE reviewer replaced 2 duplicates of published questions). AI-103 stays 243 (all domain targets met).
Published GAIL questions still say "Customer Engagement Suite" (5); new ones use "Gemini Enterprise for Customer Experience".

GCP-PCA DONE 2026-10-31: Professional Cloud Architect (guide read 2026-10-31; 6 sections 25/17.5/17.5/15/12.5/12.5%, 22 tasks,
2 h, 50-60 q, 55 assumed, pass mark unpublished, 2 case studies = 20-30%), 274 questions in b01-b11 from PLAN.md (about 25% on the four
case studies via `tools/qgen/GCP-PCA-cases.md`, own-words digest), each reviewed (about 60 fixes; reviewers replaced ~15 duplicates of
published questions: ingest batches one by one and tell running reviewers). Study guide 26 days (D1 7, D2 6, D3 5, D4 3, D5 3, D6 1, final),
4 writers + 4 reviewers (about 120 fixes, mostly case-digest drift); glossary +9 `gcp-*` terms, 22 tagged. Docs facts: Document AI built-in
Human in the Loop deprecated 2024-01-16; Binary Authorization continuous validation Preview (not keyed); Migration Center rapid cost estimate
Preview (not keyed); gsutil legacy, `gcloud storage` recommended; Service Catalog not keyed (Deployment Manager ended 2026-03-31);
Cloud SQL Managed Connection Pooling needs Enterprise Plus; NotebookLM is now "Gemini Notebook Enterprise".
PCA docs re-check DONE 2026-10-31: Workload Identity Federation, Apigee SpikeArrest/Quota and hybrid, CUD vs Spot, Cloud Trace, VPC-SC/firewall
policy/IAP, Cloud Logging all match docs. Gemini Cloud Assist: product page says investigations/proactive operations are private preview, docs
overview shows no label; kept (named in the exam guide) with an Availability note in G: (Q009002, Q009003, Q009038, e01) and study days 2, 23.

## Databricks (started 2026-10-31)
Rules and facts: `tools/qgen/DATABRICKS.md`. Vendor `databricks` (new tab); exam code `DBX-DEA` (no official code). Network: databricks.com and
docs.databricks.com were opened in the environment's network settings on 2026-10-31 (Spark API docs still 403 via the proxy).
DBX-DEA DONE 2026-10-31: Data Engineer Associate (guide updated 2026-08-06; 7 sections 6/21/22/16/10/10/15%, 33 tasks, 45 scored single-answer
multiple choice + up to 10 unscored, 90 min, USD 200, pass mark unpublished, code SQL when possible else Python), 225 questions in b01-b09 (single
answer only), each reviewed (about 55 fixes). Study guide 20 days (D1 1, D2 4, D3 4, D4 2, D5 2, D6 3, D7 3, final), 3 writers + 3 reviewers (about
55 fixes); glossary +14 `dbx-*` terms, 22 tagged. Docs facts: SQL DENY is hive_metastore-only (not Unity Catalog) while ABAC DENY policies are Beta;
Beta/Preview kept out of keys (multiple triggers per job, job completion trigger, run-duration thresholds, unique constraint, SQL Alert task, ABAC on
views, metastore-level policies); JDBC via `dbtable` subquery (no documented `query` option); Trigger.Once deprecated (availableNow); "standard
connectors" is not a docs term (the guide text is inferred). Checked only from standard Spark knowledge (re-check when Spark docs are reachable):
unionByName(allowMissingColumns), DataFrame.summary quartiles, spark.default.parallelism RDD-only.

## HashiCorp (started 2026-10-31)
Rules and facts: `tools/qgen/TERRAFORM.md`. Vendor `hashicorp` (tab "HashiCorp", phone short name "HC"); exam code `TF-TA004` (Terraform Associate 004).
TF-TA004 DONE 2026-10-31: content list read 2026-10-31 (8 objectives, 37 sub-objectives; 1 h, online proctored, Terraform 1.12, USD 70.50; question count,
weights and pass mark NOT published, so mock uses 50 questions, equal weights, `weightsAssumed`), 266 questions in b01-b09 (one batch per section + a D4 top-up
for the thin 004-new topics), each reviewed (about 50 fixes; reviewers replaced ~10 duplicates and fixed invalid one-line HCL blocks). Study guide 18 days,
3 writers + 3 reviewers (about 45 fixes); glossary +13 `tf-*` terms, 14 tagged. Docs facts: `terraform refresh` and `taint` deprecated (teach `-refresh-only`,
`-replace`); S3 DynamoDB locking deprecated (`use_lockfile`); write-only arguments need 1.11, ephemeral values 1.10, check blocks 1.5; `removed` block needs
`from` + `lifecycle` and destroys by default; kept out of keys: generated configuration (experimental), `const` variables, Terraform policy, anything tier/edition-bound.
Checked only from general knowledge (re-check): Vault provider dynamic credentials (Learn tutorial only), `terraform plan -detailed-exitcode` is verified.
VLT-VA003 DONE 2026-10-31: Vault Associate 003 (content list read 2026-10-31; 9 objectives, 40 sub-objectives; 1 h, online proctored, Vault 1.19; question count, weights
and pass mark NOT published: mock uses 50 questions, equal weights), 253 questions in b01-b09 (one batch per section), each reviewed (about 60 fixes; reviewers replaced ~15
duplicates). Study guide 15 days, 3 writers + 3 reviewers (about 25 fixes); glossary +14 `vlt-*` terms, 19 tagged. Docs facts: default max TTL 32 days; `generate-root -init`
returns a nonce; policy matching: different patterns use only the highest-priority match (first glob occurring later wins), identical patterns merge; SSH dynamic keys removed in
1.13; Agent API proxy deprecated; Agent persistent cache Kubernetes-only; VSO instant updates and CSI driver Enterprise-only; replication, performance standbys, Seal HA Enterprise;
raft-wal experimental. Checked only from memory (re-check): Seal HA seal-count limit; hvs./hvb./hvr. token prefixes are on the tokens docs (confirmed).

TF-IEP002 bank DONE 2026-11-01 (branch `tf-iep002`, unmerged): Terraform Infrastructure Engineer Professional (002), exam page read 2026-11-01 (7 sections, 43 objectives, 90 min,
Terraform 1.15 tested, launch at IBM TechXchange 2026; question count, weights, pass mark unpublished: mock uses 60 q, equal weights, own domain labels). 252 questions in b01-b09
from PLAN.md, each reviewed (about 30 fixes; invalid one-line HCL stems, unconfirmed claims reframed). Docs show v1.17: nothing added after 1.15 keyed (state show -json 1.16,
native Terraform policy 1.17, variable `deprecated` 1.15, `const` module sources out). Unconfirmed on docs (re-check): exact "Cycle"/"Missing resource instance key"/"Duplicate object key"
messages (b01), `-lock-timeout` default 0s (b05), cross-variable validation version. Report `need` shows 300 (default); 252 is the chosen target.
TF-IEP002 study guide DONE 2026-11-01: 20 days (D1 4, D2 3, D3 4, D4 2, D5 2, D6 2, D7 2, final), 3 writers + 3 reviewers (about 20 fixes: outputs take only `precondition`, speculative plans not run for fork PRs, cost data only in policy checks, dynamic credentials "may interfere" not lookup order); glossary +10 `tf-*` terms (Sonnet-reviewed), 13 tagged. Unconfirmed error-message strings were turned into descriptions.

## Future: other certifications (researched 2026-10-29, not started)
Ideas the owner asked to keep for later. Each needs its vendor's guide and docs hosts allowed in the environment's
network settings (only docs.aws.amazon.com, learn.microsoft.com and cloud.google.com/learn pages are reachable now).
- Palantir Foundry Aware (re-checked 2026-11-11): learn/certification.palantir.com still 403; staff posts on
  community.palantir.com (now allowed) confirm only: free, based on the Foundry & AIP Aware course. No guide, domains,
  question count or pass mark, so not started (facts in `tools/qgen/PALANTIR.md`). DONE 2026-11-12 as `PLTR-AWARE` (see Now).
- Google Cloud: other Professional exams (Cloud Architect, ACE, GAIL, CDL done, see the Google Cloud section).
- Out of scope (hands-on, not multiple choice): Kubernetes CKA/CKAD, Palantir Specialist.

## Palantir (started 2026-10-14)
State 2026-10-15: PLTR-AIE 400, PLTR-DE 400 (b01-b50 each), PLTR-APD 400 (b01-b50: pilot + six rounds + capstone). Rules and checked facts in
`tools/qgen/PALANTIR.md`.
Done 2026-10-15:
- Guides re-read: DE/AIE unchanged (95 q, 70%, no weights); APD guide read (85 q, 3 h, 70%, 8 domains), exam added.
- Doc review of the recurring platform claims (transactions, file syncs, restricted views, markings). Four DE
  questions contradicted the docs and were rewritten in `PLTR-DE/f01.txt` (pinned ids).
- Old Pages address `/aws_qbank/`: owner decided not to redirect (2026-10-15); `/cert-bank/` is the only address.
Next:
- Doc review, second pass done 2026-10-16 (Automate identity/scoping/retries, object and property security
  policies, restricted-view column limits, virtual tables): 5 more questions fixed (PLTR-DE f02, PLTR-APD f01).
- D6/D8 precise review done 2026-10-16 (165 control-naming questions, NOT stems, AI FDE items): 3 more fixed.
  Total 12 questions corrected by doc review. Palantir work is closed; reopen only when a guide changes or a
  learner reports an error (record the doc URL with the fix, as in PALANTIR.md).
- Re-check the guides before each phase; if weights appear, replace the equal weights and drop `weightsAssumed`.

State on 2026-09-30: 4,502+ questions in 12 exams, all with detailed explanations (`data/explanations/<EXAM>.json`).
Done the same day (see git log): bookmarks load only needed exams, explanations split from exam files, section
(domain/task) filter chips with per-domain accuracy (localStorage only) and "one section only" mock exams,
`qgen check` guards superseded blocks, `.claude/agents` has explanation-writer / batch-reviewer / question-writer /
fix-writer. Reinforcement batches (each fact-checked by an independent reviewer before ingest): AIF D4 +30,
AIP D3 +30, AIB D3 +20, and +20 in the security/governance domain of DEA (D4), SAA (D1), DVA (D2), SOA (D4),
MLA (D4), SAP (T1.2/T1.4/T2.3/T3.2), DOP (D6), ANS (D4), SCS (D6). Pools are now 356-445 per exam.

## 0. Open idea: answer-position/length stats after the reinforcement
`python3 tools/qgen/qgen.py report` is clean (no length bias flags over the limit); nothing to do unless new
batches are added.

## 1. Keep availability notes current
Explanations mention services closed to new customers (verified 2026-09-30 against the AWS "service availability
change" pages): CloudTrail Lake (2026-05-31), Audit Manager (2026-04-30), Incident Manager / Migration Hub /
Application Discovery Service / Snowball Edge (2025-11-07), Glacier vaults (2025-12-15), CodeGuru Security
(ended 2025-11-20), S3 Select (2024-07), Timestream for LiveAnalytics (2025-06-20), QLDB (ended 2025-07-31).
Also moved to maintenance on 2026-04-30 (closed to new customers): App Runner, ARC readiness check, Glue Ray jobs,
IoT FleetWise, Comprehend topic modeling / event detection / prompt safety, Rekognition streaming events and batch
image content moderation, SNS Message Data Protection. Sunset: RDS Custom for Oracle, WorkMail, WorkSpaces Thin
Client, AWS Service Management Connector (mention removed from Q001823). App Runner and ARC readiness check already
carry an availability note in their explanations. Re-check every few months; the original Security Hub is now
"Security Hub CSPM" (don't state a rename date).

Found 2026-10-22 (study-guide review): Amazon Q Business closed to new customers 2026-07-31 (successor Amazon Quick)
and Amazon Kendra 2026-07-30 (successor Bedrock Knowledge Bases); QuickSight now offered as Quick Sight inside
Amazon Quick; AppStream 2.0 renamed WorkSpaces Applications (2025-11-06). Study guides and the AIB/AIF/AIP
question-bank items are annotated (explain batches AIF-C01/e14, AIP-C01/e16).

Re-check 2026-10-22 (AWS "Service Availability Updates" of 2026-06-30 and 2026-09-29, service docs):
- Amazon Bedrock Agents (launched 2023-11) renamed **Amazon Bedrock Agents Classic**, closed to new customers
  2026-07-30 (maintenance: existing customers keep using it). New agent work goes to **Amazon Bedrock AgentCore**.
  Exam guides may still say "Bedrock Agents"; where it is the keyed answer it stays the intended answer.
- Amazon Cognito Sync and AWS Directory Service Simple AD: closed to new customers 2026-07-30 (successors: AppSync
  with DynamoDB; AWS Managed Microsoft AD). AWS IoT Device Defender Detect: closed to new customers 2026-08-31.
- Amazon Mechanical Turk: end of support 2026-09-29 (closed); SageMaker Ground Truth and Augmented AI (A2I) still
  run with private or vendor workforces, but the Mechanical Turk (public) workforce option is gone.
  SageMaker Ground Truth Plus: end of support 2026-06-30.
- Amazon DevOps Guru: closed to new customers 2026-10-29, end of support 2027-09-30 (use CloudWatch anomaly
  detection / alarms; AWS also points to Amazon DevOps Agent for investigations).
- Amazon Pinpoint: closed to new customers 2025-05-20, end of support 2026-10-30 (engagement features to Amazon
  Connect, email to SES; SMS/voice/push APIs continue as AWS End User Messaging).
- Also closed 2026-10-29: WorkSpaces Secure Browser, Chime SDK SIP media application, standalone Infrastructure
  Composer console (end of support 2026-12-07; the VS Code Toolkit experience stays). Not mentioned in the bank.
Found 2026-10-29 (C03 study-guide review, docs.aws.amazon.com) — DONE the same day:
- AWS X-Ray SDKs and daemon in maintenance mode since 2026-02-25 (security fixes only; AWS recommends OpenTelemetry/ADOT).
  Note added to the 8 questions that mention the SDK (explain batches SAA-C03/e14, AIP-C01/e19, SOA-C03/e14,
  DVA-C02/e14, SAP-C02/e17) and to DVA-C02 study days 22 and 25.
- AWS Copilot CLI end of support 2026-06-12: no question mentions it; the DVA-C03 study guide (day 20) notes it.
- AWS Migration Evaluator is still live (AWS Transform assessments import its Quick Insights files) but its docs URLs
  are gone and SAP-C03 does not list it in scope; AWS Transform assessments build the TCO business case. The 3
  questions keyed to it (Q001176, Q001177, Q003045) stay in SAP-C02 with a note (SAP-C02/e17) and were excluded from
  SAP-C03 (shares.json + `qgen share SAP-C03`, which now also removes newly excluded ids). SAP-C02 study day 28 notes it.
Annotated in explain batches AIB-C01/e17, AIF-C01/e15, AIP-C01/e17-e18, MLA-C01/e14, SOA-C03/e13, DEA-C01/e14,
SAP-C02/e16. Next re-check: around 2027-01 (after the Q4 availability update).

## 2. Reveal frame cost (no action needed)
Profiling (4x CPU) shows the ~100 ms frame is one ~45-70 ms Layout on any reveal, independent of list size; it is the
explanation text layout itself (`.explain{contain:layout style}` already cut it ~25 %). Re-measured 2026-10-28 with an
in-page click (Playwright's `pg.click()` adds its own scrolling/hit-testing to the measured frames, ~30 ms of noise):
plain reveals 17-67 ms, diagram reveals 50-150 ms (big SVG + icons + getBBox label measurement; varies with machine
load). Diagram styles are now injected during the idle warm-up and the diagram renders one frame after the text
(small gain); `content-visibility` on cards and splitting edge drawing into another frame did not help.
`loading_perf_test.py` now clicks in-page, allows 100 ms for plain and 200 ms for diagram reveals, re-measures once on
fresh cards after a failed round (one-off VM spikes), and checks the warm-up directly (sprite + styles present).

## 3. First-load latency (measured 2026-10-29)
Playwright, 390x844, 4x CPU, gzip like GitHub Pages; "first card" = navigation to first question card.
Before: 4G (9 Mbps/85 ms) 1.1-1.5 s, slow 3G (1.6 Mbps/150 ms) 2.8-2.9 s. Causes: the Google Fonts stylesheet was
render-blocking (the page script and every data fetch waited ~0.8 s on 3G), and the exam file and the domain/task files
(exam-specs/-domains/-tasks/-shared-tasks) were fetched one after the other. Fixed (fonts non-blocking with preconnect,
display=swap fallback; exam file + meta in parallel): 4G 0.9-1.2 s, 3G 2.35 s (SAP-C03, 509 questions, 2.9 s: 132 KB gzip
exam file). Remaining cost grows with pool size: the exam file (~0.26 KB gzip per question) and all cards render at once
(~130 ms long task at 4x CPU for 500 cards; `content-visibility:auto` keeps layout cheap). Revealing an answer before the
idle prefetch of `data/explanations/<EXAM>.json` (up to 331 KB gzip) finishes waits 1.5-2.2 s on slow 3G. Ideas if pools
pass ~700: render the first ~50 cards then the rest on idle, or split explanation files per domain.

## Tooling notes
- Test helpers (2026-11-08): `tools/testkit.py` has `serve(root)` (port-0 static server) and `Checker`; all browser tests use it, the two fixed-port tests moved to port 0. New tests: `import testkit` (diagrams/*.py add `tools/` to `sys.path`). Not done on purpose: sharing `esc` needs a shared script (cache-bust risk). Exam lists merged 2026-12-01 (branch exam-lists). Done 2026-11-08: `lsGet/lsSet/lsDel` + `fetchData` inside index.html/mock.js/study.js (PR 115); `qgen.py` `check`/`ingest`/`build`/`share` split into helpers plus `read_json`/`write_json` (outputs of check/report/plan diffed identical; file is longer, 781 -> ~920 lines).
- Tech-debt pass (2026-10-30): tests matched only AWS exam file names (`[A-Z]{3}-C\d{2}`), so 7 Palantir/Azure exams
  were never loaded by mock_e2e/loading_perf/diagram tests; now any exam code. New drift checks: index.html EXAMS and
  EXAM_LEVEL must match exam-specs.json (vendor_tabs_test), js/study.js STUDY_EXAMS must list every guide (study_test).
  Removed the stale, unused `data/_manifest.json` (broke the `_` rule) and 1.8 MB of one-off tool output
  (tools/hardened, tools/explanations, tools/distractor_rewrites, factual_fixes.json, rebalance_answers.py; in git
  history). fetch() in mock.js/study.js now checks r.ok. `.handoff/` is in .gitignore.
- Subagent token savings (2026-10-30, owner request): `tools/learn_fetch.py` shared docs cache (main article text only,
  `--grep` for the relevant lines); batches carry `# src:` lines for reviewers; `qgen check --siblings` catches
  overlaps between parallel batches before review; `expand-exam` writes `PLAN.md` (topics owned per batch) first, uses
  25-30-question batches, Sonnet for format-only work, and ingests each batch as soon as it is reviewed; question
  writers no longer use worktree isolation (they wrote into stale worktrees and could not see new registrations);
  agent reports are capped (writers 150 words, reviewers 200). Foundry status facts moved to `tools/qgen/AZURE-status.md`.
- `tools/diagrams/build_assets.py` reuses icons already in `assets/aws-icons.svg` when the icon pack is missing, so
  it works on any PC; only brand-new icons need the pack (path as first argument).
- Windows cp949: file I/O in tools now passes `encoding="utf-8"`; `qgen.py` and `diagrams/check.py` reconfigure stdout.
  If a new script prints or reads non-ASCII, do the same.
