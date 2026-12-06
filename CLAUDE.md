# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Practice notebooks behind the "NumPy to Transformers" study page. `README.md` has the layout and workflow; the points below are what is easy to get wrong.

## Commands

```
python3 build.py    # problems.json -> notebooks/, site/*.json, README stage table
python3 check.py    # executes every notebook; prints ALL OK or the failing tests
```

Only numpy is needed. Problems are NumPy / pure Python by design (no torch), so they run anywhere, including a fresh Colab.

## Rules

- Edit `problems.json`, `notebook_text/`, or `site/index.html`. Never hand-edit `notebooks/` or `site/*.json`: `build.py` overwrites them.
- Run `build.py` then `check.py` after any change. `check.py` must print ALL OK before committing or publishing.
- Every problem's top-level names (functions, classes, test helpers) must be unique across all problems: the all-in-one notebook runs every cell in one namespace, and `build.py` resolves each stage notebook's dependencies by name.
- Starters raise `NotImplementedError` so practice tests report TODO. E16 is the exception (buggy code to debug); add any similar problem to `PRACTICE_FAILS` in `check.py`.
- Tests compare against a slow reference or a closed form, never against the solution function, and every test cell ends with `run(test_x)`.
- No em dashes in problem text.

## Publishing the page

The page is artifact `01f41a26-70f4-43e9-a39d-cd3e92be7f4b` (https://claude.ai/artifact/1EzVmP64UePwD2xQSxZyzr). It is shared publicly, so republishing needs `shared_live: "public"` and `artifact_title: "NumPy to Transformers"`. Publish all four files in `site/` with `publish_files`. Company names on reported rounds are fine on the page; interview dates are not included.

The page's Colab links point at `alfred-cueva/job-prep` on `main` and use the path rule `notebooks/{practice,solutions}/NN_<stage short, lowercased>.ipynb`, computed in both `build.py` (`stage_path`) and `site/index.html` (`NB`). Renaming a stage's `short` or reordering stages changes those paths in both.

## Source material

Some problems were ported from the user's separate hand-written practice repo. Do not edit that repo from here.
