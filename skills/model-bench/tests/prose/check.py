"""Checks for the prose test. They cover only the brief's limits; the writing is for a person to judge."""
import re


def check(ws, test_dir, final_text):
    results = []
    for name in ("encryption.md", "bonds.md"):
        path = ws / name
        text = path.read_text(errors="replace") if path.exists() else ""
        words = len(text.split())
        results.append({"name": f"{name} is 200 to 300 words", "ok": 200 <= words <= 300, "detail": f"{words} words"})
        results.append({"name": f"{name} is plain paragraphs",
                        "ok": bool(text) and not re.search(r"(?m)^\s*(#|[-*+] |\d+\. |\|)|\*\*", text)})
    return results
