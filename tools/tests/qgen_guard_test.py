"""qgen guards: python3 tools/tests/qgen_guard_test.py
- writers ledger (tools/qgen/writers.json): an older batch file cannot revert a question a later file rewrote
  (stem/options or explanation) unless --force; the latest writer can always re-ingest; ingest records itself;
- wording lint: old service names per exam guide and closed/sunset services in correct options are warnings, and the
  published bank is clean (qgen.py lint);
- diagrams: every diagrams/<id>.json stores the hash of its question's current correct option text(s), and dsl.py
  keeps a stale hash until the drawing changes or the id is confirmed."""
import json, pathlib, shutil, sys, tempfile, io, contextlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from testkit import Checker
sys.path.insert(0, str(ROOT / "tools" / "qgen"))
import qgen
sys.path.insert(0, str(ROOT / "tools" / "diagrams"))
import dsl

C = Checker(); check = C.check
state = qgen.load_state()
W = qgen.load_writers()


def blocks_of(path):
    built = [b for b in (qgen.build(b, []) for b in qgen.parse(path)) if b]
    return qgen.ledger_blocks([b for b in built if b.get("explain_only")], [b for b in built if not b.get("explain_only")], state)


def superseded(rel, writers=W, force=False):
    return qgen.superseded_errors(rel, blocks_of(qgen.BATCHES / rel), writers, force)


# ---- ledger file
seqs = list(W["files"].values())
check("writers.json: sequence numbers are unique integers", len(set(seqs)) == len(seqs) and all(isinstance(n, int) for n in seqs))
named = {f for k in qgen.WRITER_KINDS for f in W[k].values()}
check("writers.json: every writer is a known batch file", named <= set(W["files"]), sorted(named - set(W["files"]))[:5])
check("writers.json: every listed batch file exists", all((qgen.BATCHES / f).exists() for f in W["files"]),
      [f for f in W["files"] if not (qgen.BATCHES / f).exists()][:5])

# ---- the reported cases
check("ANS-C01/f02 (older I: Q001742) is refused", any("Q001742" in e and "ANS-C01/f34.txt" in e for e in superseded("ANS-C01/f02.txt")))
check("ANS-C01/f34 (latest writer of Q001742) re-ingests", superseded("ANS-C01/f34.txt") == [])
check("DBX-DEP/e90 (older explain block of Q011049) is refused", any("Q011049" in e and "DBX-DEP/e03.txt" in e for e in superseded("DBX-DEP/e90.txt")))
check("DBX-DEP/e03 (latest writer of Q011049) re-ingests", superseded("DBX-DEP/e03.txt") == [])
check("--force lets the older file through", superseded("ANS-C01/f02.txt", force=True) == [])

# ---- every recorded writer may re-ingest its own blocks
bad = []
for f in sorted(named):
    errs = superseded(f)
    for k, label in zip(qgen.WRITER_KINDS, ("stem/options", "explanation")):
        mine = {q for q, w in W[k].items() if w == f}
        bad += [e for e in errs if f" {label} superseded" in e and any(f" {q} " in e for q in mine)]
check("every latest writer re-ingests what it owns without a superseded error", not bad, bad[:3])

# ---- rules on a synthetic ledger
L = {"files": {"X/b01.txt": 1, "X/e02.txt": 2, "X/f03.txt": 3}, "stem": {"Q1": "X/f03.txt"}, "explanation": {"Q2": "X/e02.txt"}}
blk = lambda q, s=True, x=True: [("line 1", q, s, x)]
check("older full block of a rewritten stem: error", len(qgen.superseded_errors("X/b01.txt", blk("Q1"), L, False)) == 1)
check("older full block of a rewritten explanation: error", len(qgen.superseded_errors("X/b01.txt", blk("Q2"), L, False)) == 1)
check("a short block that keeps the explanation: no explanation error", qgen.superseded_errors("X/b01.txt", blk("Q2", x=False), L, False) == [])
check("newer file than the writer: no error", qgen.superseded_errors("X/f03.txt", blk("Q2"), L, False) == [])
check("a never-ingested file is the newest: no error", qgen.superseded_errors("X/b09.txt", blk("Q1"), L, False) == [])
check("a question without an entry: no error", qgen.superseded_errors("X/b01.txt", blk("Q7"), L, False) == [])
L2 = json.loads(json.dumps(L))
qgen.record_writes("X/b01.txt", [("Q1", True, True, True), ("Q9", True, True, False)], L2)
check("record_writes: the file gets the next sequence number and owns what it rewrote",
      L2["files"]["X/b01.txt"] == 4 and L2["stem"]["Q1"] == "X/b01.txt" and L2["explanation"]["Q1"] == "X/b01.txt")
check("record_writes: a question it created needs no entry", "Q9" not in L2["stem"])
check("after a forced ingest the newer file is refused in turn", len(qgen.superseded_errors("X/f03.txt", blk("Q1"), L2, False)) == 1)

# ---- check() end to end on copies (ingest itself stubbed: only the ledger is written)
tmp = pathlib.Path(tempfile.mkdtemp())
try:
    (tmp / "DBX-DEP").mkdir()
    for f in ("e03.txt", "e90.txt"):
        shutil.copy(qgen.BATCHES / "DBX-DEP" / f, tmp / "DBX-DEP" / f)
    saved = qgen.BATCHES, qgen.WRITERS, qgen.ingest_explanations
    qgen.BATCHES, qgen.WRITERS = tmp, tmp / "writers.json"
    qgen.save_writers(W)
    qgen.ingest_explanations = lambda xs: [(x["id"], False, True, True) for x in xs if not x.get("services_only")]
    def run(*a, **k):
        with contextlib.redirect_stdout(io.StringIO()):
            return qgen.check(*a, **k)
    check("check(): the older explain file fails", run(tmp / "DBX-DEP/e90.txt") is False)
    check("check(): the latest explain file passes", run(tmp / "DBX-DEP/e03.txt") is True)
    check("ingest --force of the older file passes and records it", run(tmp / "DBX-DEP/e90.txt", write=True, force=True) is True
          and qgen.load_writers()["explanation"]["Q011049"] == "DBX-DEP/e90.txt")
    check("check(): now the formerly latest file is refused", run(tmp / "DBX-DEP/e03.txt") is False)
    check("re-ingesting the latest writer stays allowed (idempotent)", run(tmp / "DBX-DEP/e90.txt", write=True) is True)
finally:
    qgen.BATCHES, qgen.WRITERS, qgen.ingest_explanations = saved
    shutil.rmtree(tmp)

# ---- wording lint
check("published bank: no old-name or closed-key warnings (qgen.py lint)", qgen.lint_published() == [], qgen.lint_published()[:5])
warn = lambda codes, text: qgen.old_name_warnings("w", codes, [("option A", text)])
check("old name outside the guides that use it: warning", len(warn(["GCP-PCA"], "Run the Spark job on Dataproc")) == 1)
check("old name the exam guide still uses: no warning", warn(["GCP-PDE"], "Run the Spark job on Dataproc") == [])
check("rule stays inside its vendor (Azure Log Analytics is not renamed)", warn(["AZ-104"], "Send logs to Log Analytics") == []
      and len(warn(["GCP-PCA"], "Query them with Log Analytics")) == 1)
check("Kinesis Data Firehose: DEA-C01 guide yes, SAA-C03 no", warn(["DEA-C01"], "Amazon Kinesis Data Firehose") == []
      and len(warn(["SAA-C03"], "Amazon Kinesis Data Firehose")) == 1)
check("retired first exam hands over to the live shared exam", qgen.guide_exam(["SAP-C02", "SAP-C03"]) == "SAP-C03")
check("an exam without a live guide follows its successor", qgen.guide_exam(["MLA-C01"]) == "MLA-C02")
closed = lambda stem, key, codes=("DVA-C02",), qid=None: qgen.closed_key_warnings("w", qid, list(codes), stem, [key])
check("closed service keyed for a new build: warning", len(closed("A team is building a new web service.", "Deploy it on AWS App Runner")) == 1)
check("closed service the customer already uses: no warning", closed("A team already uses AWS App Runner for a service.", "Deploy it on AWS App Runner") == [])
check("closed-key rows reviewed as ok stay quiet", closed("Neutral stem.", "Use SageMaker Model Monitor", ("AIF-C01",), "Q000030") == [])
check("not an AWS exam: no closed-key warning", closed("New build.", "App Runner", ("GCP-ACE",)) == [])
t = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8")
t.write("@ GCP-PCA D1 T1.1 applied use-case\nS: A retailer needs to run nightly Spark batch jobs over files in Cloud Storage with minimal cluster management.\n"
        "A: Run the jobs on Dataproc clusters\nB: Run them on Cloud Run\nC: Run them in BigQuery\nD: Run them on GKE\nK: A\n"
        "W: Spark: right.\nX: B=Run: no | C=BigQuery: no | D=GKE: no\nT: Spark.\n")
t.close()
items = [b for b in (qgen.build(b, []) for b in qgen.parse(t.name)) if b]
check("check(): a new block with an old name gets the warning", any("Dataproc" in w for w in qgen.wording_findings(items, state)))
pathlib.Path(t.name).unlink()

# ---- diagram key hashes
qs = dsl.keyed_texts()
stale = [p.stem for p in sorted((ROOT / "diagrams").glob("Q*.json"))
         if json.loads(p.read_text(encoding="utf-8")).get("keyHash") != dsl.key_hash(qs.get(p.stem, []))]
check("every diagram stores the hash of its question's current keyed text", not stale, stale[:5])
dsl._keyed = {"Q1": ["new answer"]}
spec = {"id": "Q1", "cols": 1, "groups": [], "nodes": [], "edges": []}
old = {"id": "Q1", "keyHash": dsl.key_hash(["old answer"]), **{k: v for k, v in spec.items() if k != "id"}}
check("recompile keeps a stale hash (check.py keeps failing)", dsl.with_key_hash(spec, old, set())["keyHash"] == old["keyHash"])
check("--confirm takes the current hash", dsl.with_key_hash(spec, old, {"Q1"})["keyHash"] == dsl.key_hash(["new answer"]))
check("a redrawn diagram takes the current hash", dsl.with_key_hash({**spec, "cols": 2}, old, set())["keyHash"] == dsl.key_hash(["new answer"]))
check("a new diagram takes the current hash, right after its id", list(dsl.with_key_hash(spec, None, set()))[:2] == ["id", "keyHash"])
check("hash ignores option order and spacing", dsl.key_hash(["a  b", "c"]) == dsl.key_hash(["c", "a b"]))
sys.exit(C.exit())
