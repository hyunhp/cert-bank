"""Run every test suite (the list CLAUDE.md requires before a commit), in parallel, and print one summary.

    python3 tools/run_tests.py            # all suites, 4 at a time
    python3 tools/run_tests.py -j 1       # one after another
    python3 tools/run_tests.py site mock  # only suites whose path contains one of the words

Each suite serves the repo on its own free port, so they can run side by side. A failing suite is run once more on its
own: a pass on the retry is reported as FLAKY (known: mock_e2e "review option entries", resume_test "answered card")
and does not fail the run. Exit code 1 if any suite fails twice."""
import concurrent.futures as cf, pathlib, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
SUITES = [
    ["node", "tools/tests/mock_unit_test.mjs"],
    ["python3", "tools/tests/study_test.py"],
    ["python3", "tools/tests/mock_e2e_test.py"],
    ["python3", "tools/tests/mock_link_test.py"],
    ["python3", "tools/tests/bookmark_backup_test.py"],
    ["python3", "tools/tests/loading_perf_test.py"],
    ["python3", "tools/tests/domain_filter_test.py"],
    ["python3", "tools/tests/vendor_tabs_test.py"],
    ["python3", "tools/tests/explain_format_test.py"],
    ["python3", "tools/tests/data_scope_test.py"],
    ["python3", "tools/tests/changes_test.py"],
    ["python3", "tools/tests/resume_test.py"],
    ["python3", "tools/tests/support_test.py"],
    ["python3", "tools/tests/site_test.py"],
    ["python3", "tools/tests/repo_hygiene_test.py"],
    ["python3", "tools/tests/qgen_guard_test.py"],
    ["python3", "tools/tests/diagrams_scroll_ui_test.py"],
    ["python3", "tools/diagrams/check.py"],
    ["python3", "tools/tests/diagrams_site_test.py"],
]


def run(cmd):
    t = time.time()
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, time.time() - t, (r.stdout + r.stderr).strip().splitlines()


def main():
    args = sys.argv[1:]
    jobs = 4
    if "-j" in args:
        i = args.index("-j"); jobs = int(args[i + 1]); del args[i:i + 2]
    suites = [s for s in SUITES if not args or any(a in s[1] for a in args)]
    t0 = time.time(); failed = flaky = 0
    with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(run, suites))
    for cmd, (code, secs, out) in zip(suites, results):
        name = cmd[1]
        if code == 0:
            print(f"ok     {secs:5.1f}s  {name}  {out[-1] if out else ''}")
            continue
        code2, secs2, out2 = run(cmd)   # retry alone, without parallel load
        fails = [l for l in out if l.startswith("FAIL")][:5]
        if code2 == 0:
            flaky += 1
            print(f"FLAKY  {secs:5.1f}s  {name}  (passed on retry)", *("         " + l for l in fails), sep="\n")
        else:
            failed += 1
            print(f"FAIL   {secs2:5.1f}s  {name}", *("         " + l for l in ([l for l in out2 if l.startswith("FAIL")][:10] or out2[-10:])), sep="\n")
    print(f"\n{len(suites) - failed}/{len(suites)} suites passed ({flaky} flaky) in {time.time() - t0:.0f}s")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
