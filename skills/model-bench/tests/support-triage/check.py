"""Checks for the support-triage test. The planted cause: rec-02 kept an expired license."""
import re


def check(ws, test_dir, final_text):
    path = ws / "answer.md"
    text = path.read_text(errors="replace") if path.exists() else ""
    low = text.lower()
    diagnosis = re.split(r"(?im)^##\s*evidence", text)[0].lower()
    reply = re.split(r"(?im)^##\s*customer reply", text)
    reply = reply[1].lower() if len(reply) > 1 else ""
    return [
        {"name": "answer.md has all four sections",
         "ok": all(re.search(rf"(?im)^##\s*{s}", text) for s in ("diagnosis", "evidence", "next steps", "customer reply"))},
        {"name": "names rec-02 as the failing node", "ok": "rec-02" in diagnosis},
        {"name": "root cause is the expired license on that node",
         "ok": bool(re.search(r"expir|restricted mode|out of date|stale|old licen", diagnosis)) and "licen" in diagnosis},
        {"name": "fix installs the current license on rec-02 and restarts",
         "ok": bool(re.search(r"(install|copy|replace|deploy|update|upload)[^\n]*licen", low)) and "restart" in low},
        {"name": "reply answers the customer's disk question",
         "ok": bool(re.search(r"disk|storage", reply))},
        {"name": "customer reply present and free of raw log lines",
         "ok": len(reply) > 200 and "[license]" not in reply},
    ]
