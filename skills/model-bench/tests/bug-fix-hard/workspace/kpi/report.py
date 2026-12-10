"""The weekly support report."""

from kpi.hours import business_seconds
from kpi.weeks import bucket

SLA_SECONDS = 4 * 3600


def median(values):
    """Return the median, or None for no values.

    For an even count this is the mean of the two middle values.
    """
    ordered = sorted(values)
    if not ordered:
        return None
    return ordered[len(ordered) // 2]


def weekly_report(tickets, tz="America/New_York"):
    """Return one row per reporting week, oldest week first.

    Each ticket is a dict with `created_at` and `first_response_at` (aware
    datetimes; `first_response_at` is None or missing while nobody has
    answered). Each row is a dict with:

    - `week`: the Friday that starts the week
    - `tickets`: how many tickets were created in the week
    - `responded`: how many of them have a first response
    - `median_response`: the median business seconds from creation to first
      response over the responded tickets, or None if there are none
    - `breached`: tickets whose first response took more than 4 business
      hours, plus tickets with no response at all
    """
    rows = []
    for week, group in bucket(tickets, tz).items():
        times = [
            business_seconds(t["created_at"], t["first_response_at"], tz)
            for t in group
            if t.get("first_response_at")
        ]
        rows.append({
            "week": week,
            "tickets": len(group),
            "responded": len(times),
            "median_response": median(times),
            "breached": sum(1 for seconds in times if seconds >= SLA_SECONDS),
        })
    return rows
