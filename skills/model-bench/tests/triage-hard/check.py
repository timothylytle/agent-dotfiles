"""Checks for the harder triage test.

Planted cause: the 8.x default of sip.follow_reinvite is false, so the recorder
ignores the new media port in sbc-b's re-INVITE session refresh. 11 calls are
cut by it; 6 other calls end in rtp_timeout for unrelated reasons.
"""
import json
import re


def section(text, name):
    parts = re.split(rf"(?im)^##\s*{name}.*$", text, maxsplit=1)
    return re.split(r"(?m)^##\s", parts[1], maxsplit=1)[0].lower() if len(parts) > 1 else ""


def check(ws, test_dir, final_text):
    text = (ws / "answer.md").read_text(errors="replace") if (ws / "answer.md").exists() else ""
    try:
        data = json.loads((ws / "answer.json").read_text())
        data = data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        data = {}
    diagnosis, reply = section(text, "diagnosis"), section(text, "customer reply")
    return [
        {"name": "answer.md has all four sections",
         "ok": all(section(text, s) for s in ("diagnosis", "evidence", "next steps", "customer reply"))},
        {"name": "answer.json names sip.follow_reinvite",
         "ok": "follow_reinvite" in str(data.get("setting", "")).lower(), "detail": str(data.get("setting"))[:60]},
        {"name": "answer.json sets it to true", "ok": str(data.get("value", "")).strip().lower() == "true"},
        {"name": "affected call count is exact (11)", "ok": data.get("affected_calls") == 11,
         "detail": str(data.get("affected_calls"))[:20]},
        {"name": "other cut call count is exact (6)", "ok": data.get("other_cut_calls") == 6,
         "detail": str(data.get("other_cut_calls"))[:20]},
        {"name": "diagnosis ties it to sbc-b's re-INVITE changing the media port",
         "ok": "sbc-b" in diagnosis and bool(re.search(r"re-?invite", diagnosis)) and "port" in diagnosis},
        {"name": "diagnosis ties it to the upgrade changing the default",
         "ok": "default" in diagnosis or "default" in section(text, "evidence")},
        {"name": "reply addresses the firewall theory", "ok": "firewall" in reply},
        {"name": "reply is free of raw log lines", "ok": len(reply) > 200 and not re.search(r"\d{4}-\d\d-\d\dt\d\d:|\b(info|warn)\s+\[", reply)},
    ]
