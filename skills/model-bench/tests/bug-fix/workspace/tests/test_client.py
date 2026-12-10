import unittest

from ticketq.client import build_search_url, fetch_all, page_count, validate_domain


class ClientTests(unittest.TestCase):
    def test_subdomain_is_allowed(self):
        self.assertEqual(validate_domain(" Acme.Example-Desk.com "), "acme.example-desk.com")

    def test_other_domain_is_refused(self):
        with self.assertRaises(ValueError):
            validate_domain("example.org")

    def test_spaces_are_encoded(self):
        url = build_search_url("acme.example-desk.com", {"subject": "lost sales report"})
        self.assertEqual(
            url,
            "https://acme.example-desk.com/api/v2/search/tickets?subject=lost%20sales%20report&page=1&per_page=30",
        )

    def test_partial_last_page_is_counted(self):
        self.assertEqual(page_count(61, 30), 3)

    def test_fetch_all_gets_the_last_page(self):
        pages = {1: ["a", "b"], 2: ["c", "d"], 3: ["e"]}
        self.assertEqual(fetch_all(pages.__getitem__, total=5, per_page=2), ["a", "b", "c", "d", "e"])


if __name__ == "__main__":
    unittest.main()
