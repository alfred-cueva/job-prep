# ML Coding Interview Practice (NumPy only)

117 problems in the order of your roadmap: NumPy → classical ML → backprop → convolutions → attention → full transformer and LLM pieces → RL → generative models → robotics → LeetCode → practical coding.

Sources for what is included: your 34 topic list, your Optimus/Autopilot Colab, the reported Tesla k means round and other reported OpenAI, Tesla, Google DeepMind, and Nvidia rounds, [Nishanth Kumar's guide](https://nishanthjkumar.com/blog/2026/Navigating-the-Industry-Job-Search-as-a-Robotics-PhD-in-2026/) (about half his interviews were NumPy/PyTorch coding), [Silvia Sapora's guide](https://silviasapora.github.io/blog/ml-interviews.html), [Alisa Liu's notes](https://alisawuffles.github.io/blog/job-search/), [Yuan Meng's MLE notes](https://www.yuan-meng.com/posts/mle_interviews/), your robotics prep list, and the 1point3acres previews. Problems marked **E**, **R**, **L**, or **P** are additions from those guides; **#n** matches your topic list.

One notebook per stage is in the [repo](https://github.com/alfred-cueva/job-prep#notebooks), with the earlier code each stage reuses preloaded. This notebook has all of them in order.

**How to use**
1. Run the helper cell once.
2. Each problem's code cell opens with its prompt as a docstring, laid out like a real interview file: Problem, Example, Implementation (timed stages), and clarifying questions with the answers to assume. Work one stage at a time: fill in the functions that raise `NotImplementedError("stage N")`, then run the test cell below. It prints `PASS`, `FAIL` (with the failing check), `ERROR` (with a traceback), or `----` for a stage you have not started.
3. Later problems reuse earlier functions (`softmax`, `conv2d_forward`, `causal_mask`, `multi_head_attention`, ...). If a later test says `----`, an earlier function may be missing.
4. Run `summary()` at the end for a scoreboard.
5. Practice with AI autocomplete turned off (Alisa: "you will underestimate your reliance otherwise"), and time yourself: most reported rounds are 45 minutes.

The tests themselves sometimes show a formula or reference computation. That is intended: reading the test before you code is what you would do with interview starter code.

**E16 is different:** its starter runs but is wrong. The job is to find and fix the bugs, so its test fails until you do.

**In Colab:** File → Upload notebook. The solutions notebook has the same structure with every function filled in; open it only after you have a passing or stuck attempt.