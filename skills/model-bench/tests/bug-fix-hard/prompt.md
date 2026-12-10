The `kpi` package in this directory builds a weekly support report from ticket timestamps. Its tests fail:

    python3 -m unittest discover -s tests -t .

Fix the package so that every function does what its docstring says. The failing tests show some of the problems, not all of them: read every function against its docstring. Don't change anything under `tests/`, and don't change a function's name or arguments.

When you're done, write `notes.md` with one line per defect you fixed. Don't ask questions; make reasonable assumptions and state them.
