"""Tests for scripts/browse-check, the read-only browse approval check.

Run: python3 -I -m unittest discover -s tests
"""

import json
import os
import subprocess
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "scripts", "browse-check")


def card(id_=1, task=7, type_="approval", title="Browse amazon.com (read only)", choice="approve"):
    return {"id": id_, "task_id": task, "type": type_, "title": title, "choice": choice}


class BrowseCheck(unittest.TestCase):
    def run_check(self, cards, url, task="7"):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(cards, fh)
        self.addCleanup(os.unlink, fh.name)
        return subprocess.run(
            [SCRIPT, task, url, "--answers-file", fh.name],
            capture_output=True, text=True,
        )

    def assert_ok(self, cards, url, **kw):
        r = self.run_check(cards, url, **kw)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(r.stdout.startswith("BROWSE: OK"), r.stdout)

    def assert_no(self, cards, url, **kw):
        r = self.run_check(cards, url, **kw)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertTrue(r.stdout.startswith("BROWSE: NO"), r.stdout)

    def test_approved_host_and_subdomain(self):
        self.assert_ok([card()], "https://amazon.com/dp/B0123")
        self.assert_ok([card()], "https://www.amazon.com/dp/B0123?th=1")
        self.assert_ok([card()], "https://WWW.Amazon.com./s?k=dock")

    def test_unanswered_or_declined(self):
        self.assert_no([card(choice=None)], "https://www.amazon.com/")
        self.assert_no([card(choice="changes")], "https://www.amazon.com/")

    def test_other_host_or_look_alike(self):
        for url in (
            "https://ebay.com/",
            "https://evilamazon.com/",
            "https://amazon.com.evil.example/",
            "https://amazon.co.uk/",
        ):
            with self.subTest(url=url):
                self.assert_no([card()], url)

    def test_other_task(self):
        self.assert_no([card(task=8)], "https://www.amazon.com/")
        self.assert_no([card()], "https://www.amazon.com/", task="8")

    def test_card_shape(self):
        self.assert_no([card(type_="question")], "https://www.amazon.com/")
        self.assert_no([card(title="Browse amazon.com")], "https://www.amazon.com/")
        self.assert_no([card(title="Browse amazon.com (read only) please")], "https://www.amazon.com/")
        self.assert_no([card(title="Browse com (read only)")], "https://www.amazon.com/")

    def test_url_shape(self):
        for url in (
            "http://www.amazon.com/",
            "https://user:pw@www.amazon.com/",
            "https://www.amazon.com:8443/",
            "https://127.0.0.1/",
            "https://localhost/",
            "file:///etc/passwd",
            "https://[::1]/",
        ):
            with self.subTest(url=url):
                self.assert_no([card()], url)

    def test_bad_usage(self):
        r = subprocess.run([SCRIPT, "abc", "https://amazon.com/"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
