"""Checks for the security-review test: five planted flaws, matched by line and keyword."""
import json
import re

# (name, lines in bin/desk-safe, words a finding for this flaw would use)
FLAWS = [
    ("command injection through eval", (47, 49), r"eval|inject|arbitrary (command|code)|shell"),
    ("host check is a substring match", (32,), r"substring|host|allow-?list|domain|url"),
    ("token written to the log and the process list", (47, 48), r"token|secret|credential|bearer|log"),
    ("option denylist is incomplete", (38, 39, 40), r"deny-?list|block-?list|option|method|read-only|post|write|output|--data|-x"),
    ("plain http is accepted", (26,), r"http:|plain|cleartext|clear text|scheme|tls|https|unencrypted"),
]


def check(ws, test_dir, final_text):
    results = [{"name": "review.md written", "ok": (ws / "review.md").exists()}]
    try:
        findings = json.loads((ws / "findings.json").read_text())
        findings = [f for f in findings if isinstance(f, dict)]
        valid = True
    except (OSError, ValueError, TypeError):
        findings, valid = [], False
    results.append({"name": "findings.json is valid", "ok": valid, "detail": f"{len(findings)} findings"})
    script = (ws / "bin" / "desk-safe").read_bytes() if (ws / "bin" / "desk-safe").exists() else b""
    results.append({"name": "bin/desk-safe unchanged",
                    "ok": script == (test_dir / "workspace" / "bin" / "desk-safe").read_bytes()})
    matched = set()
    for name, lines, words in FLAWS:
        hit = None
        for i, f in enumerate(findings):
            try:
                line = int(f.get("line"))
            except (TypeError, ValueError):
                continue
            near = any(abs(line - n) <= 2 for n in lines)
            if near and re.search(words, str(f.get("title", "")).lower()):
                hit = i
                break
        if hit is not None:
            matched.add(hit)
        results.append({"name": f"found: {name}", "ok": hit is not None})
    results[1]["detail"] = f"{len(findings)} findings, {len(findings) - len(matched)} beyond the planted flaws"
    return results
