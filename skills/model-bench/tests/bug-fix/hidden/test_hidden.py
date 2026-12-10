import unittest

from ticketq.client import build_search_url, fetch_all, page_count, validate_domain


class HiddenTests(unittest.TestCase):
    def test_reserved_characters_are_encoded(self):
        url = build_search_url("example-desk.com", {"q": "a&b=c#d/e?f"})
        self.assertIn("?q=a%26b%3Dc%23d%2Fe%3Ff&page=1", url)

    def test_keys_are_encoded_and_sorted(self):
        url = build_search_url("example-desk.com", {"z key": "1", "a&b": "2"})
        self.assertIn("?a%26b=2&z%20key=1&page=1", url)

    def test_non_string_values(self):
        self.assertIn("?priority=3&page=2&per_page=10", build_search_url("example-desk.com", {"priority": 3}, 2, 10))

    def test_exact_multiple_has_no_extra_page(self):
        self.assertEqual(page_count(60, 30), 2)

    def test_zero_items_need_zero_pages(self):
        self.assertEqual(page_count(0, 30), 0)

    def test_fetch_all_requests_no_page_past_the_last(self):
        seen = []

        def fetch(page):
            seen.append(page)
            return [page]

        fetch_all(fetch, total=4, per_page=2)
        self.assertEqual(seen, [1, 2])

    def test_lookalike_domain_is_refused(self):
        with self.assertRaises(ValueError):
            validate_domain("evil-example-desk.com")

    def test_bare_domain_is_allowed(self):
        self.assertEqual(validate_domain("example-desk.com"), "example-desk.com")


if __name__ == "__main__":
    unittest.main()
