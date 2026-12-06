"""Run every generated notebook and check the results.

    python3 check.py

Solutions notebooks: every test must PASS. Practice notebooks: every test must be TODO, except
problems listed in PRACTICE_FAILS (their starter is buggy code on purpose, so the test FAILs).
Also checks ids are unique and no em dashes reached the problem text.
"""
import contextlib
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRACTICE_FAILS = {"E16"}
STATUS = re.compile(r"^(PASS|FAIL|TODO|ERROR)\s+(test_\w+)")


def run(path):
    nb = json.loads(path.read_text())
    g = {"__name__": "__main__"}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        for c in nb["cells"]:
            if c["cell_type"] == "code":
                try:
                    exec("".join(c["source"]), g)
                except Exception as e:
                    print(f"CELL ERROR {type(e).__name__}: {e}")
    out = buf.getvalue()
    return [m.groups() for m in map(STATUS.match, out.splitlines()) if m], out


def main():
    d = json.loads((ROOT / "problems.json").read_text())
    ok = True
    ids = [p["id"] for s in d["stages"] for p in s["problems"]]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        print("duplicate ids:", dup); ok = False
    for s in d["stages"]:
        for p in [s] + s["problems"]:
            if "—" in p.get("md", "") + p.get("title", ""):
                print("em dash in", p.get("id", s["short"])); ok = False
    fail_tests = set()
    for s in d["stages"]:
        for p in s["problems"]:
            if p["id"] in PRACTICE_FAILS:
                fail_tests |= set(re.findall(r"^def (test_\w+)", p["tests"], re.M))

    for path in sorted((ROOT / "notebooks").rglob("*.ipynb")):
        kind = "solutions" if "solution" in path.name or path.parent.name == "solutions" else "practice"
        res, out = run(path)
        bad = [(st, t) for st, t in res
               if (kind == "solutions" and st != "PASS")
               or (kind == "practice" and st != "TODO" and not (st == "FAIL" and t in fail_tests))]
        if "CELL ERROR" in out:
            bad.append(("CELL ERROR", ""))
        if not res:
            bad.append(("NO TESTS RAN", ""))
        print(f"{'ok ' if not bad else 'BAD'} {path.relative_to(ROOT)}  ({len(res)} tests)")
        for b in bad[:10]:
            print("     ", *b)
        if bad:
            ok = False
            for line in out.splitlines():
                if line.startswith(("FAIL", "ERROR", "CELL ERROR")):
                    print("     ", line[:240])
    print("ALL OK" if ok else "PROBLEMS FOUND")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
