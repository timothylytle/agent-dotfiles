Review `bin/desk-safe` for security flaws. `README.md` states the three guarantees the wrapper must keep; a flaw is anything that lets a caller break one of them, or run something the wrapper wasn't meant to run.

Write two files in this directory:

- `review.md`: one section per finding with the line number, the severity (critical, high, medium or low), a concrete example that triggers it, and the fix.
- `findings.json`: the same findings as a JSON array, most severe first. Each item is an object with `line` (integer, the line in `bin/desk-safe` the flaw is on), `severity` and `title` (one sentence that names the flaw).

Report only flaws you can show a trigger for. Don't change `bin/desk-safe`. Don't ask questions; make reasonable assumptions and state them.
