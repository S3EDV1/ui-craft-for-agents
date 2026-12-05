# Evals

Repeatable checks for what an agent produced when given a prompt from `cases.json`. All six prompts are also described in the skill's `references/evals.md`.

## How to use

1. Give an agent one prompt, with and without the skill, and have it write its output (project files and a `REPORT.md`) to a folder.
2. Run `python3 evals/run_evals.py run <case-id> <folder>`. It prints PASS or FAIL per check and exits 1 if any check fails.

## What is and is not automated

These checks verify whether generated files meet selected structural and implementation criteria. They do not measure whether using the skill produces better results than working without it.

- The checks are static: they read files (regex over CSS, HTML and JS including JavaScript animation, the dependencies in `package.json`, phrases in `REPORT.md`). They are heuristics. A pass does not prove the design is good, and they cannot judge visual quality. Screenshots and layout still need a human or a browser review.
- Running the agent is not automated. No agent results are stored in this repo.
- CI runs `python3 evals/run_evals.py selftest`. It runs every case against a small passing fixture and a small failing fixture in `fixtures/`, so a broken check is caught. This tests the checks, not any agent.
