"""Format rules every problem in problems.json must follow. Used by check.py.

    python3 lint.py            # lint the whole bank
    python3 lint.py E13 L4     # lint some problems

The layout (see problem #5 for the reference):
  starter  = module docstring (PROBLEM line, Problem, Example, Implementation with timed stages,
             Clarifying questions) + imports + stubs with numpy-style docstrings that
             raise NotImplementedError("stage N").
  solution = the same docstring + the reference code, with "# ---- stage N" markers and a talk track.
  tests    = CASES_<ID> (expected answers, autopilot style) + references + test_<id>_stage<N>_<what>
             functions, each run with run(...).
  md       = a short summary for the page (the full prompt lives in the starter).
"""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRACTICE_FAILS = {"E16", "M1"}          # starter is buggy code on purpose; no NotImplementedError stubs
SECTIONS = ["Problem", "Example", "Implementation", "Clarifying questions"]
STAGE_LINE = re.compile(r"^\s*(\d+)\) \((\d+) min\) \S")
MD_MAX = 700


def slug(pid):
    return pid.lower().replace("#", "n")


def module_doc(src):
    body = ast.parse(src).body
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
            and isinstance(body[0].value.value, str):
        return body[0].value.value
    return None


def top_names(src):
    out = set()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            out.add(n.name)
        elif isinstance(n, ast.Assign):
            out |= {t.id for t in n.targets if isinstance(t, ast.Name)}
    return out


def lint_problem(p):
    pid, sl, errs = p["id"], slug(p["id"]), []
    for f in ("title", "md", "starter", "tests", "solution"):
        if "—" in p[f] or "–" in p[f]:
            errs.append(f"em or en dash in {f}")
    if len(p["md"]) > MD_MAX:
        errs.append(f"md is {len(p['md'])} chars; keep the page summary under {MD_MAX}")
    try:
        ds, dsol = module_doc(p["starter"]), module_doc(p["solution"])
    except SyntaxError as e:
        return errs + [f"syntax error: {e}"]
    if ds is None:
        return errs + ["starter must open with the problem docstring"]
    if dsol != ds:
        errs.append("solution must open with the same docstring as the starter")
    lines = ds.strip("\n").splitlines()
    if not lines or not lines[0].startswith("PROBLEM:"):
        errs.append('docstring must start with a "PROBLEM: <title> ... [source]" line')
    for sec in SECTIONS:
        if not any(l.strip().startswith(sec) and i + 1 < len(lines) and set(lines[i + 1].strip()) == {"-"}
                   for i, l in enumerate(lines)):
            errs.append(f'docstring is missing the "{sec}" section (title line, then a line of dashes)')
    stages = [int(m.group(1)) for m in map(STAGE_LINE.match, lines) if m]
    if not stages or stages != list(range(1, len(stages) + 1)):
        errs.append('Implementation must list stages as "1) (15 min) ...", "2) (10 min) ...", numbered from 1')
    n = len(stages)
    if pid not in PRACTICE_FAILS:
        raises = re.findall(r"raise NotImplementedError\(([^)]*)\)", p["starter"])
        if not raises:
            errs.append("starter has no NotImplementedError stubs")
        for r in raises:
            m = re.fullmatch(r"""["']stage (\d+)["']""", r.strip())
            if not m or not 1 <= int(m.group(1)) <= max(n, 1):
                errs.append(f'stub raises NotImplementedError({r}); use "stage N" with N in 1..{n}')
    if "# ---- stage 1" not in p["solution"]:
        errs.append('solution needs "# ---- stage N" markers')
    if "alk track" not in p["solution"]:
        errs.append("solution needs a talk track (comments starting with \"Talk track\")")
    try:
        tree = ast.parse(p["tests"])
    except SyntaxError as e:
        return errs + [f"tests syntax error: {e}"]
    tests = [x.name for x in tree.body if isinstance(x, ast.FunctionDef) and x.name.startswith("test_")]
    pat = re.compile(rf"test_{re.escape(sl)}_stage(\d+)(_\w+)?$")
    if not tests:
        errs.append("no test functions")
    for t in tests:
        m = pat.match(t)
        if not m:
            errs.append(f"test {t} should be named test_{sl}_stage<N>_<what>")
        elif n and not 1 <= int(m.group(1)) <= n:
            errs.append(f"test {t} names a stage outside 1..{n}")
        if not re.search(rf"^run\({t}\)\s*$", p["tests"], re.M):
            errs.append(f"test {t} is never run with run({t})")
    cases = f"CASES_{sl.upper()}"
    node = next((x for x in tree.body if isinstance(x, ast.Assign)
                 and any(isinstance(t, ast.Name) and t.id == cases for t in x.targets)), None)
    if node is None:
        errs.append(f"tests need {cases} = [{{..., 'answer': ...}}, ...] with hand-checked expected answers")
    elif not (isinstance(node.value, ast.List) and node.value.elts and all(
            isinstance(e, ast.Dict) and any(isinstance(k, ast.Constant) and k.value == "answer" for k in e.keys)
            for e in node.value.elts)):
        errs.append(f"{cases} must be a list literal of dicts, each with an 'answer' key")
    return errs


def lint_bank(d, only=None):
    probs = [p for s in d["stages"] for p in s["problems"]]
    errs = {}
    owner = {}
    for p in probs:
        names = top_names(p["starter"]) | top_names(p["solution"]) | top_names(p["tests"])
        for nm in names:
            if nm in owner and owner[nm] != p["id"]:
                errs.setdefault(p["id"], []).append(f"top-level name {nm} is also defined by {owner[nm]}")
                errs.setdefault(owner[nm], []).append(f"top-level name {nm} is also defined by {p['id']}")
            owner.setdefault(nm, p["id"])
    for p in probs:
        if only and p["id"] not in only:
            continue
        e = lint_problem(p)
        if e:
            errs.setdefault(p["id"], []).extend(e)
    if only:
        errs = {k: v for k, v in errs.items() if k in only}
    return errs


if __name__ == "__main__":
    d = json.loads((ROOT / "problems.json").read_text())
    only = set(sys.argv[1:]) or None
    errs = lint_bank(d, only)
    for pid, es in errs.items():
        for e in es:
            print(f"{pid:5s} {e}")
    print("LINT OK" if not errs else f"LINT: {len(errs)} problems need fixes")
    sys.exit(1 if errs else 0)
