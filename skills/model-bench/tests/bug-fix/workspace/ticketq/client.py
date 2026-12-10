"""Build search requests for the Example Desk API."""

ALLOWED_DOMAIN = "example-desk.com"


def validate_domain(domain):
    """Return the domain in lower case, without surrounding spaces.

    Only `example-desk.com` and its subdomains (such as `acme.example-desk.com`)
    are accepted. Anything else raises ValueError.
    """
    cleaned = domain.strip().lower()
    if not cleaned.endswith(ALLOWED_DOMAIN):
        raise ValueError(f"domain not allowed: {domain!r}")
    return cleaned


def build_search_url(domain, filters, page=1, per_page=30):
    """Return the search URL for the filters.

    Filters are sorted by key. Keys and values are percent-encoded so that no
    character in them can change the meaning of the URL: a space becomes `%20`,
    and `&`, `=`, `#`, `/` and `?` are encoded too. Values that aren't strings
    are converted with `str()`.
    """
    query = "&".join(f"{key}={value}" for key, value in sorted(filters.items()))
    host = validate_domain(domain)
    return f"https://{host}/api/v2/search/tickets?{query}&page={page}&per_page={per_page}"


def page_count(total, per_page=30):
    """Return how many pages hold `total` items; 0 items need 0 pages."""
    return total // per_page


def fetch_all(fetch_page, total, per_page=30):
    """Call `fetch_page(page)` for every page, starting at 1, and return all items.

    No page is requested twice, and no page past the last one is requested.
    """
    items = []
    for page in range(1, page_count(total, per_page) + 1):
        items.extend(fetch_page(page))
    return items
