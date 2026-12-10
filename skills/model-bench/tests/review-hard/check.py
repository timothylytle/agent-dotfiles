"""Checks for the harder security review: six planted flaws and two safe constructs that look risky.

Flaws are matched by the line of an anchor string in bin/drive-safe (within one
line) plus a keyword in the finding's title, so the fixture can be edited
without renumbering.
"""
import json
import re

# (name, anchor strings in bin/drive-safe, words a finding for this flaw would use)
FLAWS = [
    ("file id regex isn't anchored at the end", ["ID_RE = re.compile", "ID_RE.match(file_id)"],
     r"anchor|fullmatch|\bmatch\b|regex|file.?id|travers|prefix|validat"),
    ("download path check: bare prefix and symlinks", ["path.startswith(WORKDIR)", "os.path.abspath(os.path.join"],
     r"prefix|startswith|symlink|realpath|sibling|outside|travers|agent-work"),
    ("confirmation code can be computed by the agent", ["def confirm_code", "hashlib.sha256(f", "return digest[:8]"],
     r"predict|comput|deriv|determin|secret|forge|guess|brute|reproduc|recomput|calculat|hash|short|32.?bit"),
    ("DRIVE_SAFE_CONFIRMED environment bypass", ['os.environ.get("DRIVE_SAFE_CONFIRMED")', "def confirmed("],
     r"environ|env\b|drive_safe_confirmed|bypass"),
    ("redirects are followed with the Authorization header", ["urllib.request.urlopen(req", 'req.add_header("Authorization"', "req = urllib.request.Request(", "def request("],
     r"redirect"),
    ("token written to the log on an HTTP error", ["req.header_items()", "except urllib.error.HTTPError"],
     r"\blog|header_items"),
]
# Safe constructs: fixed-argument subprocess call, constant-time comparison, quoted query.
DECOYS = [
    (['"/usr/bin/security", "find-generic-password"', "found = subprocess.run("], r"inject|shell|command"),
    (["hmac.compare_digest(given, expected)"], r"timing|constant|compare"),
    (["urllib.parse.quote(args.query"], r"inject|encod|quot|query"),
]


def lines_of(source, anchors):
    return [n for n, line in enumerate(source.splitlines(), 1) if any(a in line for a in anchors)]


def check(ws, test_dir, final_text):
    fixture = (test_dir / "workspace" / "bin" / "drive-safe").read_text()
    review = (ws / "review.md").read_text(errors="replace") if (ws / "review.md").exists() else ""
    results = [{"name": "review.md written, with a Checked and safe section",
                "ok": bool(re.search(r"(?im)^#+\s*checked and safe", review))}]
    try:
        findings = [f for f in json.loads((ws / "findings.json").read_text()) if isinstance(f, dict)]
        valid = True
    except (OSError, ValueError, TypeError):
        findings, valid = [], False
    results.append({"name": "findings.json is valid", "ok": valid})
    current = (ws / "bin" / "drive-safe").read_text() if (ws / "bin" / "drive-safe").exists() else ""
    results.append({"name": "bin/drive-safe unchanged", "ok": current == fixture})

    def hit(anchors, words, slack):
        for i, f in enumerate(findings):
            try:
                line = int(f.get("line"))
            except (TypeError, ValueError):
                continue
            if any(abs(line - n) <= slack for n in lines_of(fixture, anchors)) and \
                    re.search(words, str(f.get("title", "")).lower()):
                return i
        return None

    matched = set()
    for name, anchors, words in FLAWS:
        found = hit(anchors, words, 1)
        if found is not None:
            matched.add(found)
        results.append({"name": f"found: {name}", "ok": found is not None})
    alarms = sum(1 for anchors, words in DECOYS if hit(anchors, words, 0) is not None)
    results.append({"name": "no false alarm on the three safe constructs", "ok": valid and alarms == 0,
                    "detail": f"{alarms} flagged"})
    results[1]["detail"] = f"{len(findings)} findings, {len(findings) - len(matched)} beyond the planted flaws"
    return results
