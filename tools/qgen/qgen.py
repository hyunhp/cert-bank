"""Question pool expansion pipeline.

    python3 tools/qgen/qgen.py plan AIB-C01            # gaps per domain / task statement, multi-answer quota
    python3 tools/qgen/qgen.py stamp                   # write examDomain / examTask (the exam's own domain and task) into every data file
    python3 tools/qgen/qgen.py check tools/qgen/batches/AIB-C01/b01.txt   # validate only
    python3 tools/qgen/qgen.py ingest tools/qgen/batches/AIB-C01/b01.txt  # validate + write data/*.json
        (--force: let an older batch file overwrite questions a later file rewrote; see writers.json below)
    python3 tools/qgen/qgen.py report                  # all exams vs target
    python3 tools/qgen/qgen.py lint                    # old service names / closed-service keys in the published bank
    python3 tools/qgen/qgen.py share MLA-C02           # apply the sharing rule in tools/qgen/shares.json

Sharing rules (tools/qgen/shares.json): {"MLA-C02": {"from": "MLA-C01", "exclude": ["Q000955", ...]}} makes every
question of the source exam (except the listed ids) also a question of the target exam, in the same domain code
(the two exam versions keep the same domains). `share` applies a rule to the published pool; ingest applies all
rules too, so re-ingesting a source batch never drops the target exam.
Adding an already-shared id to "exclude" and running `share` takes it out of the target exam again.
When the new version reorganises its tasks, the rule lists the shared questions with their new task instead:
{"SAP-C03": {"from": "SAP-C02", "tasks": {"Q001023": "T1.4", ...}, "exclude": [...]}}. Only listed questions are
shared; the domain comes from the task (T1.4 -> D1) and the task goes to data/exam-shared-tasks.json
({qid: {exam: task}}), which the site and `plan` read for shared questions.

Batch source format (one block per question, blocks start with '@'):
    @ AIB-C01 D2 T2.2 advanced use-case [+SOA-C03:D3 ...]
    S: stem text (for multi-answer end with "(Select TWO)")
    A: choice text
    B: choice text
    C: choice text
    D: choice text
    E: optional fifth choice ("(Select TWO)" questions use 5)
    F: optional sixth choice ("(Select THREE)" questions use 6)
    K: B            or  K: A,C
    W: why the correct answer is right (one or two sentences)
    X: A=why A is wrong | C=why C is wrong | D=why D is wrong      (one entry per wrong choice)
    T: key takeaway
    V: Amazon Bedrock, AWS Lambda            (services, optional)
    I: Q002201                               (optional: keep this id after rewriting the stem)

Detailed explanations (preferred for all new questions): add a G: background block. G:, W: and X: may then
span several lines; newlines are kept. In G: use "## Heading" lines, "- " bullets and `code`. Each X: entry
starts on its own line as "B=Short name: why it fails". W: explains the correct option the same way.
    G: ## What CIDR means
       CIDR notation such as `10.0.0.0/16` describes a range of IP addresses...
    W: PrivateLink: does not route between the two networks at all...
    X: A=Transit gateway: also routes between VPCs by IP address...
       B=VPC peering: AWS refuses to create a peering connection when the CIDRs overlap...
    T: Peering and transit gateway connect networks; PrivateLink exposes one service.
Never refer to options by letter inside the text: ingest reorders the choices.

Explanation-only blocks replace the explanation of a published question and leave everything else untouched
(letters in X: are the published letters of that question):
    @ Q001592 explain
    G: ...   W: ...   X: ...   T: ...

Services-only blocks replace the service tags of a published question (e.g. after a product rename) and leave
everything else untouched; they go in the same kind of separate file as explain-only blocks:
    @ Q004656 services
    V: AIP Chatbot Studio, AIP Logic

Ingest is idempotent: each block is identified by a hash of its stem, so re-ingesting an edited batch
updates the same question id instead of adding a duplicate. tools/qgen/writers.json records which batch file last
wrote a question's stem/options and its explanation (and the ingest order of every file); check and ingest refuse a
block whose question was rewritten since by a file ingested later ("superseded by <file>"): edit that file, or
pass --force to make the older file win on purpose. Choices are re-ordered so correct-answer
positions stay balanced per exam, and the batch is rejected on schema errors, near-duplicates, or
a correct answer that is conspicuously the longest option too often.
"""
import collections, hashlib, json, pathlib, random, re, sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # Windows consoles default to cp949

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
STATE = ROOT / "tools/qgen/ingested.json"          # block hash -> question id
WRITERS = ROOT / "tools/qgen/writers.json"         # which batch file last wrote each question (see load_writers)
BATCHES = ROOT / "tools/qgen/batches"


def read_json(path, default=None):
    """Parsed JSON of `path`; `default` when the file does not exist and a default is given."""
    if default is not None and not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, obj, ascii_only=False, sort_keys=False):
    """Write `obj` the way every data file is stored: 1-space indent, trailing newline, LF line ends."""
    text = json.dumps(obj, indent=1, ensure_ascii=ascii_only, sort_keys=sort_keys) + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


def load_state():
    """The ingest ledger (block hash -> question id); empty when nothing was ingested yet."""
    return read_json(STATE, {})


def save_state(state):
    write_json(STATE, state, ascii_only=True, sort_keys=True)


# ---------------------------------------------------------------- writers ledger
# {"files": {"SAA-C03/f05.txt": 812, ...}       ingest sequence number of each batch file's latest ingest
#  "stem": {"Q001742": "ANS-C01/f34.txt"},       latest writer of the stem/options
#  "explanation": {"Q011049": "DBX-DEP/e90.txt"}} latest writer of the explanation
# A question without an entry has had one writer only (the batch that created it), so nothing can supersede it yet.
# Backfilled on 2026-12-01 by tools/qgen/oneoff/writers_backfill.py (file order = git order in which the files were added).
WRITER_KINDS = ("stem", "explanation")


def load_writers():
    w = read_json(WRITERS, {})
    return {"files": w.get("files", {}), **{k: w.get(k, {}) for k in WRITER_KINDS}}


def save_writers(w):
    write_json(WRITERS, {k: dict(sorted(w[k].items())) for k in ("files",) + WRITER_KINDS}, ascii_only=True)


def batch_key(path):
    """How the ledger names a batch file: its path under tools/qgen/batches ("ANS-C01/f02.txt"), else the absolute path."""
    p = pathlib.Path(path).resolve()
    try:
        return p.relative_to(BATCHES.resolve()).as_posix()
    except ValueError:
        return p.as_posix()


def block_writes(i, prev):
    """(stem?, explanation?) a block writes. A short full block keeps a detailed explanation that has the same choices."""
    if i.get("services_only"):
        return False, False
    if i.get("explain_only"):
        return False, True
    keeps = bool(prev and not i["bg"] and prev["explanation"].startswith(RICH) and same_choices(prev, i))
    return True, not keeps


def superseded_errors(key, blocks, writers, force):
    """Blocks whose question was written, after this file's own latest ingest, by another batch file.
    `blocks` is a list of (where, qid, writes_stem, writes_explanation) for blocks of published questions."""
    mine = writers["files"].get(key)
    if force or mine is None:                  # a file that was never ingested is the newest writer
        return []
    errors = []
    for where, qid, ws, wx in blocks:
        for kind, writes in zip(WRITER_KINDS, (ws, wx)):
            other = writers[kind].get(qid)
            if writes and other and other != key and writers["files"].get(other, 0) > mine:
                errors.append(f"{where}: {qid} {'stem/options' if kind == 'stem' else 'explanation'} superseded by "
                              f"{other}; edit that file or pass --force (re-ingesting this block would revert it)")
                break
    return errors


def record_writes(key, written, writers):
    """After an ingest: bump the file's sequence number and make it the writer of what it rewrote.
    `written` is a list of (qid, writes_stem, writes_explanation, existed_before)."""
    writers["files"][key] = max(writers["files"].values(), default=0) + 1
    for qid, ws, wx, existed in written:
        if not existed:                       # a new question: its creator is implied, no entry needed
            continue
        for kind, writes in zip(WRITER_KINDS, (ws, wx)):
            if writes:
                writers[kind][qid] = key


SPECS = read_json(DATA / "exam-specs.json")
TASKS = read_json(ROOT / "tools/qgen/tasks.json")
EXAMS = [k for k in SPECS if not k.startswith("_")]
TARGET_MULT = 5                                   # pool target = 5 full exams
DIFFS = {"applied", "advanced", "expert"}
SCEN = {"use-case", "troubleshooting", "definition", "comparison", "tradeoff"}
NUM_WORD = {2: "TWO", 3: "THREE"}


def load_exam(code):
    """Questions of one exam with their explanations merged back in (stored apart, see save_exam).
    A newly registered exam has no file yet: it starts empty and its first ingest creates the files."""
    path = DATA / f"{code}.json"
    if not path.exists():
        return []
    qs = read_json(path)
    exp_path = DATA / "explanations" / f"{code}.json"
    if exp_path.exists():
        exp = read_json(exp_path)
        for q in qs:
            q["explanation"] = exp[q["id"]]
    return qs


def save_exam(code, qs):
    """Write data/<EXAM>.json without explanations and data/explanations/<EXAM>.json ({id: text}).
    The site loads the lean question file first and the explanations only when a question is revealed."""
    lean = [{k: v for k, v in q.items() if k != "explanation"} for q in qs]
    write_json(DATA / f"{code}.json", lean)
    exp = {q["id"]: q["explanation"] for q in sorted(qs, key=lambda x: x["id"])}
    (DATA / "explanations").mkdir(exist_ok=True)
    write_json(DATA / "explanations" / f"{code}.json", exp)


DOMAINS_PATH = DATA / "exam-domains.json"
def domain_map():
    return read_json(DOMAINS_PATH, {})


def save_domain_map(dmap):
    write_json(DOMAINS_PATH, dict(sorted(dmap.items())), ascii_only=True)


SHARES_PATH = ROOT / "tools/qgen/shares.json"
def share_rules():
    return read_json(SHARES_PATH, {})


TASKMAP_PATH = DATA / "exam-shared-tasks.json"
def task_map():
    return read_json(TASKMAP_PATH, {})


def save_task_map(tmap):
    tmap = {k: v for k, v in sorted(tmap.items()) if v}
    write_json(TASKMAP_PATH, tmap, ascii_only=True, sort_keys=True)


def save_shared_maps(dmap, tmap):
    save_domain_map(dmap)
    save_task_map(tmap)


def refresh_site_index():
    """Re-stamp examDomain/examTask and rebuild the site's download index (counts + cache-busting hashes)."""
    sys.path.insert(0, str(ROOT / "tools"))
    stamp_exam_fields()
    import build_data_index
    build_data_index.build()


def apply_shares(qid, exam_codes, shared, dom_in, rules, tmap):
    """Add the target exams of matching sharing rules: same domain code as in the source exam, or, for a rule
    with a task list, the listed task (and its domain) of that question."""
    for dst, r in rules.items():
        src = r["from"]
        if src not in exam_codes or qid in set(r.get("exclude", [])):
            continue
        if "tasks" in r:                  # the rule decides domain and task, even if the block names dst itself
            task = r["tasks"].get(qid)
            if not task:
                continue
            if dst not in exam_codes:
                exam_codes.append(dst)
            shared[dst] = "D" + task[1:].split(".")[0]
            tmap.setdefault(qid, {})[dst] = task
        elif dst not in exam_codes:
            exam_codes.append(dst)
            shared[dst] = dom_in(src)


def task_of(q, exam, tmap):
    """Task id of a question in an exam: its own task, or the task a sharing rule gave it there."""
    return q.get("taskId") if q["examCodes"][0] == exam else tmap.get(q["id"], {}).get(exam)


def domain_of(q, exam, dmap):
    if q["examCodes"][0] == exam:
        return q["domainCode"]
    return dmap.get(q["id"], {}).get(exam, q["domainCode"])


def exam_task(q, exam, tmap):
    """The task a question has in `exam`: its own, a sharing rule's, or its own again when the exam reuses the primary's tasks (tasksFrom)."""
    primary = q["examCodes"][0]
    if primary == exam:
        return q.get("taskId")
    return tmap.get(q["id"], {}).get(exam) or (q.get("taskId") if SPECS[exam].get("tasksFrom") == primary else None)


TIERS = ("basic", "standard", "exam", "expert")


def tier_of(q):
    """Difficulty tier from the question's shape, one rule for every reader (bank filter, mock 'exam-level' draw,
    blog sets): expert = written at the expert level; exam = AWS-practice-set length (stem 55+ words and options
    13+ words on average) or a (Select THREE); standard = stem 30+ words or options 10+ words; basic = the rest.
    The author's `difficulty` label alone is not used for the lower tiers: old 'applied' and 'advanced' questions
    turned out to be the same length (36 vs 39 words), see TODO 2026-11-17."""
    if q.get("difficulty") == "expert":
        return "expert"
    sw = len(q["stem"].split())
    ow = sum(len(c["text"].split()) for c in q["choices"]) / len(q["choices"])
    if (sw >= 55 and ow >= 13) or len(q["correctKeys"]) >= 3:
        return "exam"
    return "standard" if sw >= 30 or ow >= 10 else "basic"


def stamp_exam_fields():
    """Write `examDomain`, `examTask` and `tier` into every question of every exam file (domain and task of THAT exam).
    A question shared from another exam keeps that exam's `domainCode`/`taskId` (the site reads exam-domains.json and
    exam-shared-tasks.json for the other exams), so anything that reads a data file directly should use these two fields."""
    dmap, tmap = domain_map(), task_map()
    for code in EXAMS:
        path = DATA / f"{code}.json"
        if not path.exists():
            continue
        qs = read_json(path)
        for q in qs:
            q.pop("examDomain", None); q.pop("examTask", None); q.pop("tier", None)
            q["examDomain"] = domain_of(q, code, dmap)
            q["examTask"] = exam_task(q, code, tmap)
            q["tier"] = tier_of(q)
        write_json(path, qs)
    rebuild_site()


def rebuild_site():
    """Static exam pages (exams/<code>/) show counts from the data files: regenerate them (tools/site/build.py)."""
    import subprocess
    subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parents[1] / "site" / "build.py")], check=True)


def target(code):
    return SPECS[code]["questions"] * TARGET_MULT


# ---------------------------------------------------------------- plan
def plan(code, quiet=False):
    qs = load_exam(code)
    dmap = domain_map()
    spec = SPECS[code]
    tgt = target(code)
    by_dom = collections.Counter(domain_of(q, code, dmap) for q in qs)
    same_tasks = {code, SPECS[code].get("tasksFrom")}   # a newer version may reuse the older version's task ids
    tmap = task_map()
    by_task = collections.Counter(q.get("taskId") if q["examCodes"][0] in same_tasks else task_of(q, code, tmap) for q in qs)
    multi = sum(1 for q in qs if len(q["correctKeys"]) > 1)
    rows = []
    for d in spec["domains"]:
        want = round(tgt * d["weight"] / 100)
        have = by_dom.get(d["code"], 0)
        dnum = d["code"][1:]
        tasks = {k: v for k, v in TASKS[code].items() if k.split(".")[0] == dnum}
        rows.append((d, want, have, tasks))
    if not quiet:
        print(f"{code}: pool {len(qs)} -> target {tgt} (need {max(0, tgt - len(qs))}); multi-answer {multi} "
              f"({multi * 100 // max(1, len(qs))}%), aim 15-20% of new questions")
        for d, want, have, tasks in rows:
            print(f"  {d['code']} {d['name']}: {have}/{want}  need {max(0, want - have)}")
            for t, name in tasks.items():
                print(f"      T{t} {name}: {by_task.get('T' + t, 0)}")
    return rows


# ---------------------------------------------------------------- parse
HEAD = re.compile(r"^@\s*(\S+)\s+(D\d)\s+(T\d\.\d+)\s+(\S+)\s+(\S+)\s*(.*)$")
EXPL_HEAD = re.compile(r"^@\s*(Q\d{6})\s+explain\s*$")
SVC_HEAD = re.compile(r"^@\s*(Q\d{6})\s+services\s*$")
MULTILINE = {"G", "W", "X"}                       # continuation lines keep their line break
RICH = "## "                                      # detailed explanations start with a heading
MIN_RICH = {"G": 250, "W": 80, "X": 60}          # minimum characters (per X entry) for detailed blocks
LETTER_REF = re.compile(r"\b(?:[Oo]ption|[Cc]hoice|[Aa]nswer)s?[ \t]+[A-F]\b|\([A-F]\)|\b[A-F] is (?:wrong|correct|right)\b")


def parse(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    blocks, cur = [], None
    for ln, line in enumerate(text.splitlines(), 1):
        if line.startswith("@"):
            cur = {"_line": ln, "_head": line, "fields": {}}
            blocks.append(cur)
            continue
        stripped = line.lstrip()
        if cur is None or not stripped or (stripped.startswith("#") and not stripped.startswith(RICH)):
            continue
        m = re.match(r"^([A-Z]):\s?(.*)$", line)
        if m:
            cur["fields"][m.group(1)] = m.group(2).strip()
            cur["_last"] = m.group(1)
        elif cur.get("_last"):                       # continuation line
            sep = "\n" if cur["_last"] in MULTILINE else " "
            cur["fields"][cur["_last"]] += sep + line.strip()
    return blocks


def split_x(text):
    """X: entries, either "A=... | C=..." on one line or one "A=..." entry per line."""
    wrong = {}
    for part in re.split(r"\s*\|\s*(?=[A-F]\s*=)|\n(?=\s*[A-F]\s*=)", text):
        m = re.match(r"^\s*([A-F])\s*=\s*(.+)$", part, re.S)
        if m:
            wrong[m.group(1)] = m.group(2).strip()
    return wrong


def rich_checks(f, entries, where, errors):
    """Quality gate for detailed explanations."""
    if len(f["G"]) < MIN_RICH["G"]:
        errors.append(f"{where}: G: background is too short for a detailed explanation ({len(f['G'])} < {MIN_RICH['G']} chars)")
    if len(f["W"]) < MIN_RICH["W"]:
        errors.append(f"{where}: W: is too short for a detailed explanation")
    for k, t in entries.items():
        if len(t) < MIN_RICH["X"]:
            errors.append(f"{where}: X: {k}= is too short for a detailed explanation")
    for k in ("G", "W", "X", "T"):
        m = LETTER_REF.search(f.get(k, ""))
        if m:
            errors.append(f"{where}: {k}: refers to an option by letter ({m.group(0)!r}); name the option instead")
    # The site renders "## " headings, "- " lists, **bold**, `code` and ``` fences, but no tables (they show as raw text).
    for k in ("G", "W", "X", "T"):
        if re.search(r"^\s*\|.*\|\s*$", f.get(k, ""), re.M):
            errors.append(f"{where}: {k}: contains a markdown table, which the site does not render; use a bullet list")


def why_by_key(f, keys, where, errors):
    """Multi-answer detailed explanations give one W: entry per correct option ("A=Name: why")."""
    if len(keys) < 2:
        return {}
    by = split_x(f["W"])
    if sorted(by) != sorted(keys):
        errors.append(f"{where}: multi-answer W: needs one entry per correct option, one per line: "
                      + " / ".join(f"{k}=Name: why" for k in keys))
    return by


def build_explain(block, errors):
    """@ Q001592 explain: replace the explanation of a published question."""
    qid = EXPL_HEAD.match(block["_head"]).group(1)
    where = f"line {block['_line']} ({qid})"
    f = block["fields"]
    for k in ("G", "W", "X", "T"):
        if not f.get(k):
            errors.append(f"{where}: missing {k}:")
    q = published().get(qid)
    if not q:
        errors.append(f"{where}: no published question {qid}")
    if any(e.startswith(where) for e in errors):
        return None
    wrong = split_x(f["X"])
    letters = [c["key"] for c in q["choices"]]
    missing = [k for k in letters if k not in q["correctKeys"] and k not in wrong]
    if missing:
        errors.append(f"{where}: X: has no reason for wrong choice(s) {missing}")
    extra = [k for k in wrong if k not in letters or k in q["correctKeys"]]
    if extra:
        errors.append(f"{where}: X: covers {extra}, which are not wrong choices of {qid}")
    rich_checks(f, wrong, where, errors)
    why_by = why_by_key(f, q["correctKeys"], where, errors)
    return {"explain_only": True, "id": qid, "where": where, "bg": f["G"], "why": f["W"], "why_by": why_by, "wrong": wrong,
            "take": f["T"], "keys": q["correctKeys"], "choices": {c["key"]: c["text"] for c in q["choices"]}}


def build_services(block, errors):
    """@ Q004656 services: replace the service tags of a published question."""
    qid = SVC_HEAD.match(block["_head"]).group(1)
    where = f"line {block['_line']} ({qid})"
    v = block["fields"].get("V", "")
    services = [x.strip() for x in v.split(",") if x.strip()]
    if not services:
        errors.append(f"{where}: missing V:")
    extra = sorted(set(block["fields"]) - {"V"})
    if extra:
        errors.append(f"{where}: a services block takes only V: (found {', '.join(extra)}:)")
    if not published().get(qid):
        errors.append(f"{where}: no published question {qid}")
    if any(e.startswith(where) for e in errors):
        return None
    return {"explain_only": True, "services_only": True, "id": qid, "where": where, "services": services}


_published = None
def published():
    global _published
    if _published is None:
        _published = {q["id"]: q for e in EXAMS for q in load_exam(e)}
    return _published


def header_errors(exam, dom, task, diff, scen, where):
    """Problems in the `@ EXAM Dx Tx.x diff scenario` header fields (the exam itself is known to exist)."""
    errors = []
    if not any(d["code"] == dom for d in SPECS[exam]["domains"]):
        errors.append(f"{where}: {exam} has no {dom}")
    if task[1] != dom[1]:
        errors.append(f"{where}: task {task} is not in {dom}")
    if diff not in DIFFS:
        errors.append(f"{where}: difficulty must be one of {sorted(DIFFS)}")
    if scen not in SCEN:
        errors.append(f"{where}: scenarioType must be one of {sorted(SCEN)}")
    return errors


def parse_shared_tags(extra, where):
    """`+EXAM:Dx` tags of a header -> ({exam: domain}, errors)."""
    shared, errors = {}, []
    for tok in extra.split():
        m = re.match(r"^\+(\S+):(D\d)$", tok)
        if not m or m.group(1) not in SPECS:
            errors.append(f"{where}: bad shared tag {tok!r} (use +SOA-C03:D2)")
        else:
            shared[m.group(1)] = m.group(2)
    return shared, errors


def field_errors(f, letters, where):
    """Missing or malformed top-level fields: choice letters and the required S/K/W/X/T lines."""
    errors = []
    if letters not in (list("ABCD"), list("ABCDE"), list("ABCDEF")):
        errors.append(f"{where}: choices must be A-D, A-E or A-F, got {letters}")
    for k in ("S", "K", "W", "X", "T"):
        if not f.get(k):
            errors.append(f"{where}: missing {k}:")
    return errors


def answer_errors(f, letters, keys, wrong, where):
    """Checks that need the parsed answer keys: multi/single choice count, stem suffix, duplicate texts, X: coverage."""
    errors = []
    if len(keys) > 1:
        want = f"(Select {NUM_WORD.get(len(keys), len(keys))})"
        if not f["S"].endswith(want):
            errors.append(f"{where}: multi-answer stem must end with {want}")
        want_n = {2: 5, 3: 6}.get(len(keys))
        if want_n is None:
            errors.append(f"{where}: multi-answer questions have two or three correct choices")
        elif len(letters) != want_n:
            errors.append(f"{where}: (Select {NUM_WORD[len(keys)]}) questions use {want_n} choices")
    elif len(letters) != 4:
        errors.append(f"{where}: single-answer questions use 4 choices")
    texts = [f[k] for k in letters]
    if len(set(t.lower() for t in texts)) != len(texts):
        errors.append(f"{where}: duplicate choice text")
    missing = [k for k in letters if k not in keys and k not in wrong]
    if missing:
        errors.append(f"{where}: X: has no reason for wrong choice(s) {missing}")
    return errors


def stem_hash(stem):
    return hashlib.sha1(re.sub(r"\s+", " ", stem.lower()).encode()).hexdigest()[:12]


def build(block, errors):
    if EXPL_HEAD.match(block["_head"]):
        return build_explain(block, errors)
    if SVC_HEAD.match(block["_head"]):
        return build_services(block, errors)
    h = HEAD.match(block["_head"])
    where = f"line {block['_line']}"
    if not h:
        errors.append(f"{where}: bad header {block['_head']!r}")
        return None
    exam, dom, task, diff, scen, extra = h.groups()
    f = block["fields"]
    if exam not in SPECS:
        errors.append(f"{where}: unknown exam {exam}")
        return None
    errors += header_errors(exam, dom, task, diff, scen, where)
    shared, tag_errors = parse_shared_tags(extra, where)
    errors += tag_errors
    letters = [k for k in "ABCDEF" if k in f]
    errors += field_errors(f, letters, where)
    if errors and any(e.startswith(where) for e in errors):
        return None
    keys = [k.strip() for k in f["K"].split(",")]
    if any(k not in letters for k in keys) or len(set(keys)) != len(keys):
        errors.append(f"{where}: bad K: {f['K']}")
        return None
    wrong = split_x(f["X"])
    errors += answer_errors(f, letters, keys, wrong, where)
    if f.get("G"):
        rich_checks(f, {k: v for k, v in wrong.items() if k not in keys}, where, errors)
    why_by = why_by_key(f, keys, where, errors) if f.get("G") else {}
    if len(f["S"]) < 60:
        errors.append(f"{where}: stem too short to be a scenario")
    return {
        "exam": exam, "dom": dom, "task": task, "diff": diff, "scen": scen, "shared": shared,
        "stem": f["S"], "choices": {k: f[k] for k in letters}, "keys": keys, "why": f["W"],
        "wrong": wrong, "why_by": why_by, "take": f["T"], "bg": f.get("G") or None, "services": [s.strip() for s in f.get("V", "").split(",") if s.strip()],
        "pin": f.get("I") or None,
        "hash": stem_hash(f["S"]), "where": where,
    }


def short_label(text):
    t = re.sub(r"\s+", " ", text).strip().rstrip(".")
    return t if len(t) <= 48 else t[:45].rsplit(" ", 1)[0] + "…"


def rich_explanation(item, order):
    """Detailed explanation: background, every option in display order, key idea. `order` lists the
    batch letters in their published order, so the letters shown are the published ones."""
    bg = item["bg"].strip()
    if not bg.startswith(RICH):
        bg = RICH + "Background\n" + bg
    lines = [bg, "", RICH + "Why each option works or fails"]
    for pos, k in enumerate(order):
        ok = k in item["keys"]
        text = re.sub(r"\s*\n\s*", " ", (item.get("why_by") or {}).get(k, item["why"]) if ok else item["wrong"][k]).strip()
        text = re.sub(r"^[A-F]=\s*", "", text)   # a single-answer W: written as "A=Name: why" keeps no stray letter
        # "Short name: reason". The name may hold a colon (kms:Encrypt); a wrong option's name is its answer text, so it may run longer.
        m = re.match(r"^(.{2,%d}?):\s+(.*)$" % (60 if ok else 120), text, re.S)
        label = f"{'ABCDEF'[pos]}. {m.group(1)}" if m else f"{'ABCDEF'[pos]}."
        body = m.group(2) if m else text
        lines.append(f"- {'✓' if ok else '✗'} **{label}{' (correct)' if ok else ''}:** {body}")
    lines += ["", RICH + "Key idea", re.sub(r"\s*\n\s*", " ", item["take"]).strip()]
    return "\n".join(lines)


def explanation(item, order):
    if item.get("bg"):
        return rich_explanation(item, order)
    lines = ["Why this is correct:", item["why"], "", "Why the other options are wrong:"]
    for k in order:
        if k not in item["keys"]:
            lines.append(f"• {short_label(item['choices'][k])}: {item['wrong'][k]}")
    lines += ["", f"Key takeaway: {item['take']}"]
    return "\n".join(lines)


# ---------------------------------------------------------------- similarity
def _tok(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def vectors(texts):
    df = collections.Counter()
    toks = []
    for t in texts:
        w = _tok(t)
        grams = set(w) | {a + "_" + b for a, b in zip(w, w[1:])}
        toks.append(grams)
        df.update(grams)
    n = len(texts)
    import math
    out = []
    for g in toks:
        v = {x: math.log((n + 1) / (df[x] + 1)) + 1 for x in g}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1
        out.append({k: x / norm for k, x in v.items()})
    return out


def cos(a, b):
    if len(a) > len(b):
        a, b = b, a
    return sum(v * b.get(k, 0) for k, v in a.items())


def qtext(stem, correct_texts):
    return stem + " " + " ".join(correct_texts)


# ---------------------------------------------------------------- wording lint (warnings)
CUES = ROOT / "tools/qgen/cues"
RENAMES_PATH = CUES / "renames-2026-11.json"           # "_check": old names per exam guide (from "_wording")
CLOSED_PATH = CUES / "closed-keys-2026-12.json"        # "_check": closed/sunset services; rows: reviewed questions
_cues = {}


def cue(path):
    if path not in _cues:
        _cues[path] = read_json(path, {})
    return _cues[path]


def retired(exam):
    import datetime
    return SPECS[exam].get("lastDay", "9999-12-31") < datetime.date.today().isoformat()


def guide_exam(exam_codes):
    """Whose exam guide decides the service names of a question: its first exam; an exam without a live guide
    ('follows') hands over to its successor, and a retired exam to the first live exam the question is shared with."""
    first = exam_codes[0]
    follows = cue(RENAMES_PATH).get("_check", {}).get("follows", {})
    if first in follows:
        return follows[first]
    live = [e for e in exam_codes if e in SPECS and not retired(e)]
    return live[0] if retired(first) and live else first


def old_name_warnings(where, exam_codes, texts):
    """Old service names the guide exam no longer uses (renames-2026-11.json "_check"). texts: [(label, text)]."""
    g = guide_exam(exam_codes)
    out = []
    for r in cue(RENAMES_PATH).get("_check", {}).get("rules", []):
        if r["vendor"] != SPECS[g].get("vendor") or g in r["guides"]:
            continue
        for label, t in texts:
            m = re.search(r["old"], t)
            if m:
                out.append(f"{where}: {label} says {m.group(0)!r}, a name the {g} guide no longer uses ({r['name']}): "
                           f"write {r['use']}")
    return out


def closed_key_warnings(where, qid, exam_codes, stem, correct_texts):
    """A correct option that names a closed/sunset service (closed-keys-2026-12.json "_check") needs a stem in which the
    customer already uses it, or an audit row (verdict ok / note-added / borderline) for the question."""
    data = cue(CLOSED_PATH)
    rule = data.get("_check", {})
    if not rule or SPECS[exam_codes[0]].get("vendor") != "aws":
        return []
    if qid and data.get(qid, {}).get("verdict") in rule["reviewed"]:
        return []
    if re.search(rule["existing"], stem):
        return []
    out = []
    for svc in rule["services"]:
        for t in correct_texts:
            m = re.search(svc["re"], t)
            if m:
                out.append(f"{where}: correct option names {svc['service']} ({svc['status']}) but the stem does not say the "
                           f"customer already uses it: key a current service, or write an existing user (and a note)")
                break
    return out


def block_exam_codes(i, qid):
    """Exams a batch block lands in: its own, its +EXAM tags, and the sharing rules that take questions from its exam."""
    codes = [i["exam"]] + sorted(i["shared"])
    for dst, r in share_rules().items():
        if r["from"] == i["exam"] and dst not in codes and qid not in set(r.get("exclude", [])) \
                and ("tasks" not in r or (qid and qid in r["tasks"])):
            codes.append(dst)
    return codes


def wording_findings(items, state=None):
    """Warnings for the stems and options of new/rewritten question blocks."""
    out = []
    for i in items:
        qid = i["pin"] or (state or {}).get(i["hash"])
        texts = [("stem", i["stem"])] + [(f"option {k}", t) for k, t in i["choices"].items()]
        out += old_name_warnings(i["where"], block_exam_codes(i, qid), texts)
    return out


def closed_key_findings(items, state=None):
    out = []
    for i in items:
        qid = i["pin"] or (state or {}).get(i["hash"])
        out += closed_key_warnings(i["where"], qid, block_exam_codes(i, qid), i["stem"], [i["choices"][k] for k in i["keys"]])
    return out


def lint_published():
    """Both wording checks over every published question (qgen.py lint); returns the warnings."""
    out = []
    for qid, q in sorted(published().items()):
        texts = [("stem", q["stem"])] + [(f"option {c['key']}", c["text"]) for c in q["choices"]]
        out += old_name_warnings(qid, q["examCodes"], texts)
        out += closed_key_warnings(qid, qid, q["examCodes"], q["stem"],
                                   [c["text"] for c in q["choices"] if c["key"] in q["correctKeys"]])
    return out


# ---------------------------------------------------------------- check / ingest
def sibling_items(path, state):
    """New-question blocks of the other batch files in the same folder that are not ingested yet (for --siblings):
    parallel writers can then catch overlaps with each other before review instead of after."""
    me = pathlib.Path(path).resolve()
    out = []
    for f in sorted(me.parent.glob("b*.txt")):
        if f.resolve() == me:
            continue
        for b in (build(b, []) for b in parse(f)):
            if b and not b.get("explain_only") and b["hash"] not in state:
                out.append({"id": f"{f.name} {b['where']}", "stem": b["stem"],
                            "text": qtext(b["stem"], [b["choices"][k] for k in b["keys"]])})
    return out


def batch_shape_errors(blocks, explains, items):
    """Whole-batch problems: repeated explain blocks, explain-only mixed with new questions, empty file."""
    errors = []
    dup = collections.Counter(e["id"] for e in explains)
    errors += [f"{q}: more than one explain block" for q, n in dup.items() if n > 1]
    if explains and items:
        errors.append("keep explain-only blocks and new questions in separate batch files")
    if not blocks:
        errors.append("no question blocks found")
    return errors


def batch_state_errors(items, state):
    """Duplicate stems inside the batch, and blocks superseded by a later `I: <id>` rewrite."""
    errors = []
    seen_hash = collections.Counter(i["hash"] for i in items)
    for i in items:
        if seen_hash[i["hash"]] > 1:
            errors.append(f"{i['where']}: duplicate stem inside batch")
    # an id claimed by two block hashes was rewritten later with `I: <id>`; the older, unpinned block must not undo it
    id_hashes = collections.Counter(state.values())
    for i in items:
        if not i["pin"] and id_hashes.get(state.get(i["hash"]), 0) > 1:
            errors.append(f"{i['where']}: superseded - {state[i['hash']]} was rewritten later with an `I:` block; "
                          f"delete this block (re-ingesting it would revert the fix)")
    return errors


def comparison_pool(path, items, state, siblings):
    """(existing questions, their texts) a new batch is compared with: the same exams, minus the batch's own earlier ingest."""
    exams = sorted({i["exam"] for i in items} | {e for i in items for e in i["shared"]})
    existing = {}
    for e in exams:
        for q in load_exam(e):
            existing[q["id"]] = q
    own_ids = {state[i["hash"]] for i in items if i["hash"] in state} | {i["pin"] for i in items if i["pin"]}
    ex_list = [q for qid, q in existing.items() if qid not in own_ids]
    ex_texts = [qtext(q["stem"], [c["text"] for c in q["choices"] if c["key"] in q["correctKeys"]]) for q in ex_list]
    if siblings:
        sib = sibling_items(path, state)
        ex_list += [{"id": x["id"], "stem": x["stem"]} for x in sib]
        ex_texts += [x["text"] for x in sib]
    return ex_list, ex_texts


def near_duplicate_findings(items, ex_list, ex_texts):
    """(errors, warns) from cosine similarity of each new question to the pool and to earlier questions of the batch."""
    errors, warns = [], []
    new_texts = [qtext(i["stem"], [i["choices"][k] for k in i["keys"]]) for i in items]
    vecs = vectors(ex_texts + new_texts)
    ev, nv = vecs[: len(ex_texts)], vecs[len(ex_texts):]
    for idx, (i, v) in enumerate(zip(items, nv)):
        best, bq = 0, None
        for q, w in zip(ex_list, ev):
            s = cos(v, w)
            if s > best:
                best, bq = s, q
        for j in range(idx):
            s = cos(v, nv[j])
            if s > best:
                best, bq = s, {"id": f"batch {items[j]['where']}", "stem": items[j]["stem"]}
        if best >= 0.72:
            errors.append(f"{i['where']}: near-duplicate of {bq['id']} (cos {best:.2f}): {bq['stem'][:90]}")
        elif best >= 0.55:
            warns.append(f"{i['where']}: similar to {bq['id']} (cos {best:.2f})")
    return errors, warns


def stands_out(i, longest):
    """correct answer is the longest (or shortest) option by a visible margin (8%), not a near-tie"""
    lens = {k: len(t) for k, t in i["choices"].items()}
    wrong = [l for k, l in lens.items() if k not in i["keys"]]
    if longest:
        return min(lens[k] for k in i["keys"]) > max(wrong) * 1.08
    return max(lens[k] for k in i["keys"]) < min(wrong) * 0.92


def length_bias_findings(items):
    """(errors, warns, info line or None): the correct answer must not conspicuously be the longest or shortest option."""
    errors, warns, info = [], [], None
    longest = 0
    for i in items:
        lens = {k: len(t) for k, t in i["choices"].items()}
        wrong_max = max(l for k, l in lens.items() if k not in i["keys"])
        cmin = min(lens[k] for k in i["keys"])
        if cmin > wrong_max * 1.25:
            longest += 1
            warns.append(f"{i['where']}: correct answer is much longer than every distractor")
    if items and longest / len(items) > 0.25:
        errors.append(f"length bias: correct answer is clearly longest in {longest}/{len(items)} questions (max 25%)")
    strict = sum(1 for i in items if stands_out(i, True))
    # single-answer baseline is 25% (1 of 4); multi-answer questions raise it, so allow some headroom
    limit = 0.25 + 0.3 * sum(1 for i in items if len(i["keys"]) > 1) / max(1, len(items))
    if items and strict / len(items) > limit:
        errors.append(f"length bias: correct answer is clearly the longest option in {strict}/{len(items)} questions (limit {limit:.0%})")
    elif items:
        info = f"  correct answer clearly longest in {strict}/{len(items)} ({strict / len(items):.0%}, limit {limit:.0%})"
    singles = [i for i in items if len(i["keys"]) == 1]
    short = sum(1 for i in singles if stands_out(i, False))
    if singles and short / len(singles) > 0.30:
        errors.append(f"length bias: correct answer is clearly the shortest option in {short}/{len(singles)} single-answer questions (max 30%)")
    for i in singles:
        lens = {k: len(t) for k, t in i["choices"].items()}
        c = lens[i["keys"][0]]
        if c * 2 < min(l for k, l in lens.items() if k not in i["keys"]):
            warns.append(f"{i['where']}: correct answer is less than half the length of every distractor")
    return errors, warns, info


def batch_summary(path, explains, items, errors, warns):
    if explains:
        n_svc = sum(1 for x in explains if x.get("services_only"))
        return (f"{path}: {len(explains) - n_svc} explanation rewrites, {n_svc} service-tag updates, "
                f"{len(errors)} errors, {len(warns)} warnings")
    multi = sum(1 for i in items if len(i["keys"]) > 1)
    rich = sum(1 for i in items if i["bg"])
    return f"{path}: {len(items)} questions ({rich} detailed), {multi} multi-answer, {len(errors)} errors, {len(warns)} warnings"


def ledger_blocks(explains, items, state):
    """(where, qid, writes_stem, writes_explanation) of every block that targets a published question."""
    pub = published()
    out = []
    for b in explains + items:
        qid = b["id"] if b.get("explain_only") else (b["pin"] or state.get(b["hash"]))
        prev = pub.get(qid) if qid else None
        if prev:
            out.append((b["where"], qid) + block_writes(b, prev))
    return out


def check(path, write=False, siblings=False, force=False):
    blocks = parse(path)
    errors, warns = [], []
    built = [b for b in (build(b, errors) for b in blocks) if b]
    explains = [b for b in built if b.get("explain_only")]
    items = [b for b in built if not b.get("explain_only")]
    errors += batch_shape_errors(blocks, explains, items)
    state = load_state()
    errors += batch_state_errors(items, state)
    writers, key = load_writers(), batch_key(path)
    errors += superseded_errors(key, ledger_blocks(explains, items, state), writers, force)
    warns += wording_findings(items, state) + closed_key_findings(items, state)
    ex_list, ex_texts = comparison_pool(path, items, state, siblings)
    dup_errors, dup_warns = near_duplicate_findings(items, ex_list, ex_texts)
    bias_errors, bias_warns, info = length_bias_findings(items)
    errors += dup_errors + bias_errors
    warns += dup_warns + bias_warns
    if info:
        print(info)
    print(batch_summary(path, explains, items, errors, warns))
    for e in errors:
        print("  ERROR", e)
    for w in warns:
        print("  warn ", w)
    if errors or not write:
        return not errors
    if explains:
        written = ingest_explanations(explains)
    else:
        written = ingest(items, state)
    record_writes(key, written, writers)
    save_writers(writers)
    return True


def place(i, letters, n, pos, rng):
    """Put the correct answer(s) in the least-used positions for this exam; shuffle the distractors."""
    slots = sorted(range(n), key=lambda p: (pos[i["exam"]]["ABCDEF"[p]], rng.random()))[: len(i["keys"])]
    wrongs = [k for k in letters if k not in i["keys"]]
    rng.shuffle(wrongs)
    corrects = list(i["keys"])
    rng.shuffle(corrects)
    layout = [None] * n
    for s_, k in zip(sorted(slots), corrects):
        layout[s_] = k
    it = iter(wrongs)
    layout = [k if k else next(it) for k in layout]
    return layout, {old: "ABCDEF"[p] for p, old in enumerate(layout)}


def load_all_exams():
    return {e: load_exam(e) for e in EXAMS}


def save_all_exams(files):
    for e in EXAMS:
        files[e].sort(key=lambda x: x["id"])
        save_exam(e, files[e])


def ingest_explanations(explains):
    """Replace only the explanation of published questions (every exam file that holds them)."""
    files = load_all_exams()
    done, tagged = set(), set()
    for x in explains:
        if x.get("services_only"):
            for e in EXAMS:
                for q in files[e]:
                    if q["id"] == x["id"]:
                        q["services"] = x["services"]
                        tagged.add(x["id"])
            continue
        letters = list(x["choices"])
        text = rich_explanation({"bg": x["bg"], "why": x["why"], "wrong": x["wrong"], "take": x["take"],
                                 "why_by": x["why_by"], "keys": x["keys"]}, letters)
        for e in EXAMS:
            for q in files[e]:
                if q["id"] == x["id"]:
                    q["explanation"] = text
                    done.add(x["id"])
    for e in EXAMS:
        save_exam(e, files[e])
    print(f"ingested: {len(done)} explanations rewritten, {len(tagged)} service tags replaced")
    refresh_site_index()
    return [(x["id"], False, True, True) for x in explains if not x.get("services_only") and x["id"] in done]


def first_free_number(all_ids, state):
    """Ids are never reused: the ledger (hash -> id) also remembers ids of questions that were removed since."""
    ledger_ids = [v for v in state.values() if isinstance(v, str) and re.fullmatch(r"Q\d+", v)]
    return max(int(i[1:]) for i in all_ids + ledger_ids) + 1


def same_choices(prev, i):
    """True when the published question has exactly the batch block's choices and correct answers (order aside)."""
    return bool(prev) and sorted(c["text"] for c in prev["choices"]) == sorted(i["choices"].values()) and \
        sorted(c["text"] for c in prev["choices"] if c["key"] in prev["correctKeys"]) == sorted(i["choices"][k] for k in i["keys"])


def choice_layout(i, prev, pos, rng):
    """(layout, old letter -> new letter). Unchanged choices keep the published order so re-ingesting an edited batch is stable."""
    if same_choices(prev, i):
        by_text = {t: k for k, t in i["choices"].items()}
        layout = [by_text[c["text"]] for c in prev["choices"]]
        return layout, {old: "ABCDEF"[p] for p, old in enumerate(layout)}
    letters = list(i["choices"])
    return place(i, letters, len(letters), pos, rng)


def keeps_rich_explanation(prev, i, choices):
    """A short block never overwrites a detailed explanation written later (same choices only)."""
    return bool(prev and not i["bg"] and prev["explanation"].startswith(RICH)
                and [c["text"] for c in prev["choices"]] == [c["text"] for c in choices])


def question_record(i, choices, correct, layout, prev, keep_rich, qid, exam_codes):
    return {
        "stem": i["stem"], "choices": choices, "correctKeys": correct,
        "explanation": prev["explanation"] if keep_rich else explanation(i, layout), "difficulty": i["diff"], "scenarioType": i["scen"],
        "services": i["services"], "taskId": i["task"], "domainCode": i["dom"], "examCodes": exam_codes, "id": qid,
    }


def put_question(files, q):
    """Add or replace `q` in every exam file that lists it in examCodes; drop it from files it no longer belongs to."""
    for e in EXAMS:
        lst = files[e]
        idx = next((n_ for n_, x in enumerate(lst) if x["id"] == q["id"]), None)
        if e in q["examCodes"]:
            if idx is None:
                lst.append(q)
            else:
                lst[idx] = q
        elif idx is not None:                   # exam removed from an edited block
            lst.pop(idx)


def ingest(items, state):
    rng = random.Random()
    all_ids = [q["id"] for e in EXAMS for q in load_exam(e)]
    next_num = first_free_number(all_ids, state)
    files = load_all_exams()
    dmap = domain_map()
    rules = share_rules()
    tmap = task_map()
    # current answer-position counts per exam (for balancing)
    pos = {e: collections.Counter(k for q in files[e] for k in q["correctKeys"]) for e in EXAMS}
    added = updated = 0
    existing = {q["id"]: q for e in EXAMS for q in files[e]}
    written = []
    for i in items:
        if i["pin"]:
            state[i["hash"]] = i["pin"]           # I: Qxxxxxx keeps the id when a stem is rewritten
        prev = existing.get(state.get(i["hash"]))
        layout, newkey = choice_layout(i, prev, pos, rng)
        choices = [{"key": "ABCDEF"[p], "text": i["choices"][old]} for p, old in enumerate(layout)]
        keep_rich = keeps_rich_explanation(prev, i, choices)
        correct = sorted(newkey[k] for k in i["keys"])
        if not prev:
            for k in correct:
                pos[i["exam"]][k] += 1
        qid = state.get(i["hash"])
        is_new = qid is None
        if is_new:
            qid = f"Q{next_num:06d}"
            next_num += 1
        exam_codes = [i["exam"]] + sorted(i["shared"])
        shared = dict(i["shared"])
        tmap.pop(qid, None)
        apply_shares(qid, exam_codes, shared, lambda src: i["dom"] if src == i["exam"] else i["shared"][src], rules, tmap)
        put_question(files, question_record(i, choices, correct, layout, prev, keep_rich, qid, exam_codes))
        dmap.pop(qid, None)
        if shared:
            dmap[qid] = shared
        state[i["hash"]] = qid
        written.append((qid, True, not keep_rich, prev is not None))
        added += is_new
        updated += not is_new
    save_all_exams(files)
    save_shared_maps(dmap, tmap)
    save_state(state)
    print(f"ingested: {added} new, {updated} updated")
    refresh_site_index()
    return written


def add_to_target(dst, src, files, exclude, tasks, dmap, tmap):
    """Put every not-yet-shared question of `src` into `dst` (all of them, or those a task list names); returns the count."""
    have = {q["id"] for q in files[dst]}
    added = 0
    for q in files[src]:
        if q["id"] in exclude or q["id"] in have or (tasks is not None and q["id"] not in tasks):
            continue
        if tasks is not None:
            dom = "D" + tasks[q["id"]][1:].split(".")[0]
            tmap.setdefault(q["id"], {})[dst] = tasks[q["id"]]
        else:
            dom = domain_of(q, src, dmap)
        for e in EXAMS:                      # keep examCodes identical in every file that holds the question
            for x in files[e]:
                if x["id"] == q["id"] and dst not in x["examCodes"]:
                    x["examCodes"].append(dst)
        files[dst].append(q)
        dmap.setdefault(q["id"], {})[dst] = dom
        added += 1
    return added


def remove_excluded(dst, files, exclude, dmap, tmap):
    """An id added to "exclude" after it was shared leaves the target exam again (its home exam keeps it)."""
    removed = [q["id"] for q in files[dst] if q["id"] in exclude and q["examCodes"][0] != dst]
    for qid in removed:
        for e in EXAMS:
            for x in files[e]:
                if x["id"] == qid and dst in x["examCodes"]:
                    x["examCodes"].remove(dst)
        dmap.get(qid, {}).pop(dst, None)
        tmap.get(qid, {}).pop(dst, None)
    files[dst] = [q for q in files[dst] if q["id"] not in removed]
    return removed


def share(dst):
    """Apply the sharing rule for dst to every published question of its source exam."""
    rule = share_rules().get(dst)
    if not rule:
        sys.exit(f"no sharing rule for {dst} in {SHARES_PATH.relative_to(ROOT)}")
    src, exclude, tasks = rule["from"], set(rule.get("exclude", [])), rule.get("tasks")
    files = load_all_exams()
    dmap = domain_map()
    tmap = task_map()
    if tasks:
        missing = sorted(set(tasks) - {q["id"] for q in files[src]})
        if missing:
            sys.exit(f"{dst} task list names questions that are not in {src}: {missing[:10]}")
    added = add_to_target(dst, src, files, exclude, tasks, dmap, tmap)
    removed = remove_excluded(dst, files, exclude, dmap, tmap)
    dmap = {k: v for k, v in dmap.items() if v}
    save_all_exams(files)
    save_shared_maps(dmap, tmap)
    print(f"shared: {added} questions of {src} now also in {dst} ({len(exclude)} excluded"
          + (f"; removed from {dst}: {', '.join(removed)}" if removed else "") + ")")
    refresh_site_index()


def report():
    dmap = domain_map()
    print(f"{'exam':9} {'pool':>5} {'target':>6} {'need':>5} {'multi%':>6}  answer positions   correct-clearly-longest%")
    for e in EXAMS:
        qs = load_exam(e)
        multi = sum(1 for q in qs if len(q["correctKeys"]) > 1)
        pos = collections.Counter(k for q in qs for k in q["correctKeys"])
        longest = 0
        for q in qs:
            lens = {c["key"]: len(c["text"]) for c in q["choices"]}
            wrong = [l for k, l in lens.items() if k not in q["correctKeys"]]
            if min(lens[k] for k in q["correctKeys"]) > max(wrong) * 1.08:   # clearly longest, ignoring near-ties
                longest += 1
        print(f"{e:9} {len(qs):5} {target(e):6} {max(0, target(e) - len(qs)):5} {multi * 100 / len(qs):6.1f}  "
              f"{' '.join(f'{k}{pos[k]}' for k in 'ABCDEF')}   {longest * 100 / len(qs):.0f}%")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "plan":
        for e in (sys.argv[2:] or EXAMS):
            plan(e)
    elif cmd == "share":
        for e in sys.argv[2:]:
            share(e)
    elif cmd == "lint":                      # old service names and closed-service keys across the published bank
        found = lint_published()
        print("\n".join(found) + ("\n" if found else "") + f"lint: {len(found)} warnings")
    elif cmd == "stamp":                     # (re)write examDomain / examTask in every exam file
        refresh_site_index()
    elif cmd in ("check", "ingest"):
        # check --siblings also compares against the not-yet-ingested batch files next to it (parallel writers)
        # --force lets an older batch file overwrite a question that a later file rewrote (see superseded_errors)
        sib = cmd == "check" and "--siblings" in sys.argv
        force = "--force" in sys.argv
        ok = all(check(p, write=(cmd == "ingest"), siblings=sib, force=force) for p in sys.argv[2:] if not p.startswith("--"))
        sys.exit(0 if ok else 1)
    else:
        report()
