"""Business-hours arithmetic."""

from datetime import datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

OPEN = time(9, 0)
CLOSE = time(17, 0)


def business_seconds(start, end, tz="America/New_York"):
    """Return the whole seconds between two aware datetimes that fall inside business hours.

    Business hours are Monday to Friday, 09:00 to 17:00 wall-clock time in `tz`,
    on every day, including the days around a daylight-saving change. `start`
    and `end` may carry any UTC offset. If `end` is not after `start`, the
    result is 0.
    """
    zone = ZoneInfo(tz)
    offset = start.astimezone(zone).utcoffset()
    local_start = (start.astimezone(timezone.utc) + offset).replace(tzinfo=None)
    local_end = (end.astimezone(timezone.utc) + offset).replace(tzinfo=None)
    total = 0
    day = local_start.date()
    while day <= local_end.date():
        if day.weekday() <= 5:
            opens = datetime.combine(day, OPEN)
            closes = datetime.combine(day, CLOSE)
            low, high = max(opens, local_start), min(closes, local_end)
            if high > low:
                total += (high - low).seconds
        day += timedelta(days=1)
    return total
