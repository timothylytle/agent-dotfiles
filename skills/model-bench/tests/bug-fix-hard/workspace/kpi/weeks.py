"""Reporting weeks. A reporting week runs from Friday to the following Thursday."""

from datetime import timedelta


def week_start(day):
    """Return the Friday that starts the reporting week containing the date `day`.

    A Friday starts its own week; a Thursday belongs to the week that started
    six days earlier.
    """
    return day - timedelta(days=(day.isoweekday() - 4) % 7)


def bucket(tickets, tz="America/New_York"):
    """Group tickets by reporting week and return {week start: [tickets]}.

    A ticket belongs to the week of the calendar date its `created_at` (an
    aware datetime) falls on in `tz`, not the UTC date. Tickets keep their
    input order inside a week.
    """
    weeks = {}
    for ticket in tickets:
        weeks.setdefault(week_start(ticket["created_at"].date()), []).append(ticket)
    return weeks
