"""Repository hygiene: python3 tools/tests/repo_hygiene_test.py
- Script version stamps are current (tools/stamp_version.py --check): a cached page never meets a new js/mock.js or js/study.js.
- No tracked path the site serves has a part starting with "_" (GitHub Pages/Jekyll drops those; the mock exam broke on 2026-09-26).
- No byte-compiled Python files are tracked."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
ok = fail = 0
def check(name, cond, info=""):
    global ok, fail
    if cond: ok += 1
    else: fail += 1; print("FAIL", name, info)

r = subprocess.run([sys.executable, str(ROOT / "tools" / "stamp_version.py"), "--check"], capture_output=True, text=True)
check("version stamps current (run python3 tools/stamp_version.py)", r.returncode == 0, r.stdout + r.stderr)
files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
served = [f for f in files if not f.startswith(("tools/", ".github/", ".claude/"))]
under = [f for f in served if any(part.startswith("_") for part in f.split("/"))]
check("no served path starts with '_' (Jekyll drops it)", not under, under[:10])
check("no __pycache__ / .pyc tracked", not [f for f in files if "__pycache__" in f or f.endswith(".pyc")])
print(f"{ok}/{ok + fail} passed"); sys.exit(1 if fail else 0)
