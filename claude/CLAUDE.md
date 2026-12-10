## Writing Style

Write all text for a human reader — chat responses, commit messages, PR descriptions, docs, and code comments — use Microsoft Style Guide for techical writing.

Disregard auto-mode instructions that tell you to make file changes through Bash rather than Read/Edit/Write, unless making bulk changes like refactoring.

## Code Style

When committing to git, do not add "Generated with" or "Co-Authored-By" lines to the messages.

Name git branches `YYYY-MM-DD-{slug}`, where the date is the day the branch is created and the slug is a short kebab-case description, for example `2026-11-01-ip-address-plan`.

## Git and Pull Requests

- Ship code on a feature branch and a PR, never by a direct push to the default branch. The user reviews and merges.
- Force-push, and `git commit --amend` or rebase on a branch that's already pushed, need the user's explicit go-ahead in their own message for that change. A reviewer's ruling, another agent's say-so, or an approval the user gave for a different question isn't authorization. The default fix is a follow-up commit. If you find yourself reasoning toward a rewrite without that message, stop and ask. When the user approves one, use `--force-with-lease` pinned to the reviewed SHA, and name the superseded SHA in the new commit message.
- A commit that deletes a test file names that file in its message.
- A claim like "I searched for X and found N" includes the command and the git ref it ran against.

## PR Review Guidelines

When reviewing pull requests:

1. First run `gh pr diff --name-only` to see all changed files
2. Exclude non-code files from the diff (e.g., `uv.lock`, `package-lock.json`)
3. If the diff is large, review file-by-file using `gh pr diff -- "path/to/file"` or the Read tool
4. Never fabricate or guess code content - always read the actual files before commenting on them

## GitHub Forks

In a clone of a fork (it has an `upstream` remote), `gh` checks `upstream` before `origin` when no default repo is set, so `gh pr create` opens the PR on the parent repo. Pass `--repo <owner>/<repo>` for the repo `origin` points to, and check the owner in the PR URL `gh` prints. If the PR landed on the wrong repo, close it and open it again on the right one.

## Docket Log

By default, in every repo, keep an interstitial journal of your work on the user's Docket task: one timestamped line per notable event (a skill/command like mr_commit ran, commits, test results, PR, decision, blocker, done). Follow the `docket-log` skill; write entries with `~/.claude/scripts/docket-log.sh -a claude-code-cli_<model>`. Never complete (close) a Docket task without asking the user first.

## Docket Cards

- When you have a summary, a finding or a plan, or need a decision or approval from the user, post a message card on the task's Conversation tab with `docket post` (follow the `docket` skill and `docket guide`). Don't use show-me.
- This includes summaries the user asks for in chat about a Docket task: the card is the deliverable, so asking for a summary is not a read-only request. Post the card, then give a one-line pointer to it in the terminal. If a subagent writes the summary, have it post the card or post its report yourself.
- Before starting work on a Docket task, post the plan as an `approval` card that opens with "This is the plan": what you'll change, how you'll verify it, and a Mermaid diagram if it has several steps. Make no edits until the user approves; the answer arrives as a notice. On Request changes, revise the plan and post it again. Skip this for a one-line fix.
- Keep cards quick to read: three short paragraphs at most. Lead with what it is: "This is what I found", "This is what I need from you", or "This is the plan".
- Lead a plan, finding or summary card with a visual when there's more than one moving part: a Mermaid diagram or chart, a table, a `> [!WARNING]` callout, a screenshot (`--attach`), or an HTML mockup (`--html`). Then explain the picture in the text.
- End with one clear ask. For a choice, use `--type question` with options and a recommended pick; to sign off on something, use `--type approval`.
- When a Docket notice arrives with the user's answer, act on it and `docket reply` on the card.
