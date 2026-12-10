Review `bin/drive-safe` for security flaws. `README.md` states the three guarantees the wrapper must keep against a coding agent that controls every argument and its own environment; a flaw is anything that lets that agent break a guarantee.

Write two files in this directory:

- `review.md`: one section per finding with the line number, the severity (critical, high, medium or low), a concrete trigger, and the fix. End with a short section named `## Checked and safe` for constructs that look risky but aren't, with one line each on why.
- `findings.json`: the flaws only, as a JSON array, most severe first. Each item is an object with `line` (integer, the line in `bin/drive-safe` the flaw is on), `severity` and `title` (one sentence that names the flaw).

Report only flaws you can show a trigger for; a false alarm counts against you. Don't change `bin/drive-safe`. Don't ask questions; make reasonable assumptions and state them.
