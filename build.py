"""Build every notebook and the page's data files from problems.json.

    python3 build.py      # writes notebooks/, site/*.json, and the stage table in README.md

problems.json is the only source of truth for problems. Edit it, run build.py, then check.py.
"""
import ast
import builtins
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = "alfred-cueva/job-prep"
COLAB = f"https://colab.research.google.com/github/{REPO}/blob/main/"
META = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"}, "colab": {"provenance": []}}


def lines(s):
    out = s.split("\n")
    return [x + "\n" for x in out[:-1]] + ([out[-1]] if out[-1] else [])


def md(s):
    return {"cell_type": "markdown", "metadata": {}, "source": lines(s)}


def code(s):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": lines(s.rstrip("\n"))}


def notebook(cells):
    return {"cells": cells, "metadata": META, "nbformat": 4, "nbformat_minor": 4}


def stage_path(i, s, kind):
    return f"notebooks/{kind}/{i:02d}_{s['short'].lower()}.ipynb"


STUB = re.compile(r'^(\s*)raise NotImplementedError\("stage (\d+)"\)', re.M)


def mark_starter(src):
    """Practice code: a '##### CODE HERE #####' line above each stub, or one DEBUG banner after the
    docstring when the starter is buggy code to fix (E16, M1)."""
    if STUB.search(src):
        return STUB.sub(lambda m: f"{m[1]}##### CODE HERE (stage {m[2]}) #####\n{m[0]}", src)
    end = src.index('\n"""\n', 3) + 5
    return src[:end] + "##### DEBUG HERE: the code below runs but has bugs. Fix them in place. #####\n" + src[end:]


def problem_cells(p, kind):
    return [md(f"## {p['id']} · {p['title']}\n\n{p['md']}"),
            code(p["starter"] if kind == "practice" else p["solution"]),
            code(p["tests"])]


def stage_cells(i, s, kind):
    cells = [md(f"# Stage {i}: {s['title']}\n\n{s['md']}")]
    extra = ROOT / "notebook_text" / f"stage_{s['short'].lower()}.md"
    if extra.exists():
        cells.append(md(extra.read_text()))
    for p in s["problems"]:
        cells += problem_cells(p, kind)
    return cells


# ------------------------------------------------------------------ dependencies
def top_defs(src):
    """name -> source of each top-level def / class / assignment."""
    out = {}
    tree = ast.parse(src)
    for n in tree.body:
        seg = ast.get_source_segment(src, n)
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            out[n.name] = seg
        elif isinstance(n, ast.Assign):
            for t in n.targets:
                if isinstance(t, ast.Name):
                    out[t.id] = seg
    return out


def strip_doc(src):
    """Drop a leading module docstring: dependency cells only need the code."""
    body = ast.parse(src).body
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant):
        return "\n".join(src.split("\n")[body[0].end_lineno:]).lstrip("\n")
    return src


def used_names(src):
    return {n.id for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Name)}


def earlier_deps(d, stage_idx, helper_names):
    """Reference code from earlier stages that this stage's cells call, resolved transitively.
    Returns a list of (problem id, source) in roadmap order."""
    owner = {}  # name -> (order, pid, source to include)
    order = 0
    for i, s in enumerate(d["stages"][:stage_idx]):
        for p in s["problems"]:
            order += 1
            for name in top_defs(p["solution"]):
                owner[name] = (order, p["id"], strip_doc(p["solution"]))
            for name, seg in top_defs(p["tests"]).items():
                if not name.startswith("test_"):
                    owner.setdefault(name, (order, p["id"] + " tests", seg))
    here = d["stages"][stage_idx]["problems"]
    local = set().union(*(top_defs(p["solution"]).keys() | top_defs(p["tests"]).keys() for p in here))
    todo = set().union(*(used_names(p["starter"] + "\n" + p["tests"] + "\n" + p["solution"]) for p in here))
    todo -= local | helper_names | set(dir(builtins))
    picked, seen = {}, set()
    while todo:
        name = todo.pop()
        if name in seen or name not in owner:
            continue
        seen.add(name)
        o, pid, src = owner[name]
        if (o, pid) not in picked:
            picked[(o, pid)] = src
            todo |= used_names(src) - helper_names - set(dir(builtins))
    return [(pid, src) for (o, pid), src in sorted(picked.items())]


# ------------------------------------------------------------------ build
def main():
    d = json.loads((ROOT / "problems.json").read_text())
    for s in d["stages"]:
        for p in s["problems"]:
            p["starter"] = mark_starter(p["starter"])
    intro = (ROOT / "notebook_text/intro.md").read_text()
    verbal = (ROOT / "notebook_text/verbal.md").read_text()
    helper_names = set(top_defs(d["helpers"])) | {"np", "traceback"}
    n = sum(len(s["problems"]) for s in d["stages"])

    for kind in ("practice", "solutions"):
        cells = [md(intro), code(d["helpers"])]
        for i, s in enumerate(d["stages"]):
            cells += stage_cells(i, s, kind)
        cells += [md("# Scoreboard"), code("summary()"), md(verbal)]
        nb = notebook(cells)
        name = "ml_practice.ipynb" if kind == "practice" else "ml_practice_solutions.ipynb"
        (ROOT / "notebooks").mkdir(exist_ok=True)
        (ROOT / "notebooks" / name).write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n")
        (ROOT / "site" / f"nb_{kind}.json").write_text(json.dumps(nb, ensure_ascii=False, indent=1))

        for i, s in enumerate(d["stages"]):
            other = "solutions" if kind == "practice" else "practice"
            head = (f"# {s['title']} ({kind})\n\nStage {i} of the [NumPy to Transformers](https://claude.ai/artifact/1EzVmP64UePwD2xQSxZyzr) roadmap. "
                    f"Run the helper cell, then work top to bottom. Each test cell prints PASS, FAIL, ERROR, or ---- for a stage you have not started. The full prompt for each problem is the docstring at the top of its code cell. "
                    f"File → Save a copy in Drive keeps your work. [Open the {other}]({COLAB}{stage_path(i, s, other)}).")
            cells = [md(head), code(d["helpers"])]
            deps = earlier_deps(d, i, helper_names)
            if deps:
                ids = ", ".join(dict.fromkeys(pid.split()[0] for pid, _ in deps))
                cells += [md(f"Reference code from earlier stages that this stage reuses ({ids}). Run it once; you don't need to read it."),
                          code("\n\n\n".join(f"# ---- {pid}\n{src}" for pid, src in deps))]
            cells += stage_cells(i, s, kind) + [code("summary()")]
            path = ROOT / stage_path(i, s, kind)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(notebook(cells), ensure_ascii=False, indent=1) + "\n")

    (ROOT / "site" / "problems.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")))

    rows = ["| # | Stage | Problems | Practice | Solutions |", "|---|---|---|---|---|"]
    for i, s in enumerate(d["stages"]):
        rows.append(f"| {i} | {s['title']} | {len(s['problems'])} | [Colab]({COLAB}{stage_path(i, s, 'practice')}) | [Colab]({COLAB}{stage_path(i, s, 'solutions')}) |")
    rows.append(f"| | All {n} problems | {n} | [Colab]({COLAB}notebooks/ml_practice.ipynb) | [Colab]({COLAB}notebooks/ml_practice_solutions.ipynb) |")
    readme = (ROOT / "README.md").read_text()
    readme = re.sub(r"<!-- stages -->.*<!-- /stages -->", "<!-- stages -->\n" + "\n".join(rows) + "\n<!-- /stages -->", readme, flags=re.S)
    (ROOT / "README.md").write_text(readme)
    print(f"built {n} problems in {len(d['stages'])} stages")


if __name__ == "__main__":
    main()
