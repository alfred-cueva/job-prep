# job-prep

ML and robotics coding-interview problems as Colab notebooks: NumPy → classical ML → backprop → convolutions → attention → transformers and LLM systems → RL → generative models → robotics → LeetCode → practical coding. Each problem has starter code, tests, and a reference solution.

The study page with ticks, guide coverage, reported rounds, and the verbal question bank is [NumPy to Transformers](https://claude.ai/artifact/1EzVmP64UePwD2xQSxZyzr). Its Colab buttons open the notebooks below.

## Notebooks

Each stage notebook stands alone: code it reuses from earlier stages (`softmax`, `causal_mask`, ...) is preloaded in one cell. File → Save a copy in Drive keeps your work.

<!-- stages -->
| # | Stage | Problems | Practice | Solutions |
|---|---|---|---|---|
| 0 | NumPy that thinks in tensors | 4 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/00_numpy.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/00_numpy.ipynb) |
| 1 | Classical ML from scratch | 12 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/01_classical.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/01_classical.ipynb) |
| 2 | Neural nets by hand | 7 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/02_backprop.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/02_backprop.ipynb) |
| 3 | Convolutions | 6 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/03_conv.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/03_conv.ipynb) |
| 4 | Sequences and attention | 11 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/04_attention.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/04_attention.ipynb) |
| 5 | Full transformer, LLM pieces, and systems | 11 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/05_llm.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/05_llm.ipynb) |
| 6 | Reinforcement learning and control | 6 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/06_rl.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/06_rl.ipynb) |
| 7 | Generative models | 5 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/07_generative.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/07_generative.ipynb) |
| 8 | Robotics | 8 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/08_robotics.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/08_robotics.ipynb) |
| 9 | LeetCode: reported problems and core patterns | 33 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/09_leetcode.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/09_leetcode.ipynb) |
| 10 | Practical coding: one small system, grown in stages | 3 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/10_practical.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/10_practical.ipynb) |
| 11 | Mock: Samsung Research America robot intelligence screen | 23 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/11_sra.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/11_sra.ipynb) |
| 12 | Reported screens: Samsung Research America and Skild AI | 2 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/practice/12_screens.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/solutions/12_screens.ipynb) |
| | All 131 problems | 131 | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/ml_practice.ipynb) | [Colab](https://colab.research.google.com/github/alfred-cueva/job-prep/blob/main/notebooks/ml_practice_solutions.ipynb) |
<!-- /stages -->

Every problem is laid out like a real interview file: its prompt is the docstring at the top of the code (Problem, Example, timed stages, clarifying questions with the answers to assume), followed by stubs that raise `NotImplementedError("stage N")`. Every test prints `PASS`, `FAIL`, `ERROR`, or `----` for a stage not started; `summary()` is the scoreboard. E16 is a debugging problem: its starter runs but is wrong, so its test fails until you fix it.

## How it fits together

| Path | What | Edit by hand? |
|---|---|---|
| `problems.json` | Every problem (`id`, `title`, `md`, `starter`, `tests`, `solution`) grouped into stages, plus the shared helper cell. The single source of truth. | yes |
| `notebook_text/` | Intro and verbal-bank text for the all-in-one notebook. | yes |
| `site/index.html` | The study page. | yes |
| `build.py` | Writes `notebooks/`, `site/*.json`, and the table above. | |
| `lint.py` | The problem layout rules (problem `#5` is the reference). | |
| `check.py` | Runs `lint.py`, then every notebook: solutions must all PASS, practice must all print `----` (E16 FAILs on purpose). | |
| `notebooks/`, `site/*.json` | Generated. | no |

## Adding or changing a problem

```
# edit problems.json
python3 build.py && python3 check.py   # needs only numpy
git commit -am "..." && git push
```

Then republish `site/` to the page (all four files: `index.html`, `problems.json`, `nb_practice.json`, `nb_solutions.json`).

Problem ids: `#n` matches the original 34-topic list; `E` extra ML problems from interview guides and reported rounds; `R` robotics; `L` LeetCode; `P` practical coding; `M` the Samsung Research America mock; `S` reported screens, rebuilt as given. A new problem must not reuse a top-level name another problem defines, because the all-in-one notebook runs every cell in one namespace.
