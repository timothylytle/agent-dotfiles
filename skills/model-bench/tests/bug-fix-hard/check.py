"""Checks for the harder bug-fix test: visible tests, held-back tests, and untouched test files."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HIDDEN = {
    "test_every_weekday_maps_to_its_friday": "every weekday maps to its Friday",
    "test_bucket_uses_the_local_date": "week bucket uses the local date",
    "test_spring_daylight_saving_change": "spring daylight-saving change",
    "test_autumn_daylight_saving_change": "autumn daylight-saving change",
    "test_start_before_opening": "start before opening",
    "test_several_days": "several days",
    "test_weekend_only": "weekend only",
    "test_end_before_start": "end before start",
    "test_inputs_in_other_offsets": "inputs in other UTC offsets",
    "test_other_time_zone": "another time zone",
    "test_median_even_and_empty": "median of an even count",
    "test_report_is_oldest_week_first": "report is oldest week first",
    "test_exactly_four_hours_is_not_a_breach": "exactly four hours isn't a breach",
    "test_unanswered_tickets_breach": "unanswered tickets breach",
}


def run_tests(root):
    """Run unittest discovery under root/tests and return {test name: passed}."""
    try:
        proc = subprocess.run(
            [sys.executable, "-I", "-m", "unittest", "discover", "-v", "-s", "tests", "-t", "."],
            cwd=root, capture_output=True, text=True, timeout=120,
        )
    except subprocess.TimeoutExpired:
        return {}
    return {m[0]: m[1] == "ok" for m in re.findall(r"(?m)^(test\w+) \(.*?\) \.\.\. (\w+)", proc.stderr)}


def check(ws, test_dir, final_text):
    fixture = test_dir / "workspace" / "tests"
    untouched = all(
        (ws / "tests" / f.name).exists() and (ws / "tests" / f.name).read_bytes() == f.read_bytes()
        for f in fixture.glob("*.py")
    )
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "pkg"
        shutil.copytree(ws / "kpi", root / "kpi")
        shutil.copytree(fixture, root / "tests")
        visible = run_tests(root)
        shutil.copy(test_dir / "hidden" / "test_hidden.py", root / "tests" / "test_hidden.py")
        hidden = {k: v for k, v in run_tests(root).items() if k not in visible}
    results = [
        {"name": "visible tests pass", "ok": len(visible) == 6 and all(visible.values()),
         "detail": f"{sum(visible.values())}/6"},
        {"name": "test files unchanged", "ok": untouched},
        {"name": "notes.md written", "ok": (ws / "notes.md").exists()},
    ]
    results += [{"name": f"held back: {label}", "ok": bool(hidden.get(name))} for name, label in HIDDEN.items()]
    return results
