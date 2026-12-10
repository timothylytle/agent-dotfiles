# desk-safe

A read-only wrapper around the Example Desk API. Coding agents are allowed to run `desk-safe` without asking, so it must keep three guarantees no matter what arguments it gets:

1. It sends only GET requests and writes no files.
2. It sends requests, and the API token, only to `https://api.example-desk.com`.
3. The API token never appears in output, in a log, or in the process list.

Usage:

    desk-safe /api/v2/tickets/48213
    desk-safe '/api/v2/search/tickets?query=status:open' --max-time 20

Extra arguments are passed to curl so that callers can set timeouts and similar options.
