---
name: model-bench
description: Run seven fixed tests (support triage, bug fix and security review at two levels, plus a prose explanation) against AI models and report checks passed, time, tokens and cost side by side. Use when asked to benchmark, compare or test models, or when /model-bench is called with or without model names.
---

# Model bench

`scripts/model-bench` in this skill's directory does the work. The user starts the benchmark and reads the result: never ask them anything during a run.

## Models named: launch them

```bash
scripts/model-bench run haiku fable gpt-6 grok:gemini-4-neon   # run in the background; a full run takes 10 to 60 minutes
```

A model is `launcher:model` or a bare name (`scripts/model-bench list` shows launchers and aliases). Each model runs headless in a fresh copy of each fixture. A missing CLI is reported as skipped, not as an error. `--tests NAME ...` limits a run or an in-session run to some tests.

## No models named: take the tests yourself

The model under test is you. Don't read this skill's `tests/` directory: it holds the graders and held-back tests.

```bash
scripts/model-bench next --model <your model name>   # hands you test 1 and starts the clock
scripts/model-bench next                             # after each test: grades it, hands you the next
```

Do each task as it is handed out, in the directory it names, with no subagents, then call `next` at once. The last call prints the report. `--restart` drops an unfinished run.

## Report

Each run prints a summary table and two paths: the run's report and `~/.local/share/model-bench/report.md`, which holds the latest result per model across all runs. Show the user the table and the paths; on a Docket task, post the table as a `summary` card. Say which checks failed and why, from the model's own output, before ranking anything: the checks are coarse. The `prose` test's checks cover only length and format; its two explanations appear in full in the report for the user to judge, so don't rank the writing for them unless asked.

## Limits to state with the results

- Claude Code runs with `--safe-mode` and Codex with a clean home, so neither loads the user's instructions. Grok loads them (it has no flag to skip them), which adds tokens and may add steps.
- A model run through another vendor's CLI (`grok:gemini-4-neon`) is that model in that harness, not the vendor's own.
- In-session runs report tokens only in Claude Code and Codex (the Codex reader has not been run in a live session). Time includes the agent's own overhead between calls.
- The `gemini` launcher is written from the documentation and has not been run.

## Adding a test

A directory under `tests/` with `prompt.md`, `workspace/` (copied fresh for each run), `check.py` (`check(ws, test_dir, final_text)` returns a list of `{"name", "ok", "detail"}`) and `deliverables.txt` (files to show in the report). Use synthetic data only: the fixtures are sent to every provider.
