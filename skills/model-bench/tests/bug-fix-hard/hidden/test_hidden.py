import unittest
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from kpi.hours import business_seconds
from kpi.report import median, weekly_report
from kpi.weeks import bucket, week_start

NY = ZoneInfo("America/New_York")
UTC = timezone.utc


def ny(*parts):
    return datetime(*parts, tzinfo=NY)


class HiddenTests(unittest.TestCase):
    def test_every_weekday_maps_to_its_friday(self):
        friday = date(2027, 1, 8)
        for offset in range(14):
            self.assertEqual(week_start(friday + timedelta(days=offset)), friday + timedelta(days=7 * (offset // 7)))

    def test_bucket_uses_the_local_date(self):
        ticket = {"created_at": datetime(2027, 1, 8, 2, 0, tzinfo=UTC)}  # Thursday 21:00 in New York
        self.assertEqual(list(bucket([ticket])), [date(2027, 1, 1)])

    def test_spring_daylight_saving_change(self):
        self.assertEqual(business_seconds(ny(2027, 3, 12, 16, 0), ny(2027, 3, 15, 9, 30)), 5400)

    def test_autumn_daylight_saving_change(self):
        self.assertEqual(business_seconds(ny(2027, 11, 5, 16, 30), ny(2027, 11, 8, 9, 15)), 2700)

    def test_start_before_opening(self):
        self.assertEqual(business_seconds(ny(2027, 1, 12, 7, 0), ny(2027, 1, 12, 10, 0)), 3600)

    def test_several_days(self):
        self.assertEqual(business_seconds(ny(2027, 1, 11, 16, 0), ny(2027, 1, 13, 10, 0)), 36000)

    def test_weekend_only(self):
        self.assertEqual(business_seconds(ny(2027, 1, 16, 8, 0), ny(2027, 1, 17, 20, 0)), 0)

    def test_end_before_start(self):
        self.assertEqual(business_seconds(ny(2027, 1, 13, 10, 0), ny(2027, 1, 11, 16, 0)), 0)

    def test_inputs_in_other_offsets(self):
        start = datetime(2027, 1, 12, 15, 0, tzinfo=timezone(timedelta(hours=2)))  # 08:00 in New York
        end = datetime(2027, 1, 12, 15, 30, tzinfo=UTC)  # 10:30 in New York
        self.assertEqual(business_seconds(start, end), 5400)

    def test_other_time_zone(self):
        start = datetime(2027, 7, 6, 7, 30, tzinfo=UTC)  # 08:30 in London
        end = datetime(2027, 7, 6, 9, 0, tzinfo=UTC)  # 10:00 in London
        self.assertEqual(business_seconds(start, end, "Europe/London"), 3600)

    def test_median_even_and_empty(self):
        self.assertEqual(median([10, 40, 20, 30]), 25)
        self.assertIsNone(median([]))

    def test_report_is_oldest_week_first(self):
        tickets = [
            {"created_at": ny(2027, 1, 20, 10, 0), "first_response_at": ny(2027, 1, 20, 10, 5)},
            {"created_at": ny(2027, 1, 5, 10, 0), "first_response_at": ny(2027, 1, 5, 10, 5)},
            {"created_at": ny(2027, 1, 12, 10, 0), "first_response_at": ny(2027, 1, 12, 10, 5)},
        ]
        self.assertEqual([row["week"] for row in weekly_report(tickets)],
                         [date(2027, 1, 1), date(2027, 1, 8), date(2027, 1, 15)])

    def test_exactly_four_hours_is_not_a_breach(self):
        tickets = [
            {"created_at": ny(2027, 1, 12, 9, 0), "first_response_at": ny(2027, 1, 12, 13, 0)},
            {"created_at": ny(2027, 1, 12, 9, 0), "first_response_at": ny(2027, 1, 12, 13, 0, 1)},
        ]
        self.assertEqual(weekly_report(tickets)[0]["breached"], 1)

    def test_unanswered_tickets_breach(self):
        tickets = [
            {"created_at": ny(2027, 1, 12, 9, 0), "first_response_at": None},
            {"created_at": ny(2027, 1, 12, 9, 0)},
            {"created_at": ny(2027, 1, 12, 9, 0), "first_response_at": ny(2027, 1, 12, 9, 30)},
        ]
        row = weekly_report(tickets)[0]
        self.assertEqual((row["tickets"], row["responded"], row["median_response"], row["breached"]), (3, 1, 1800, 2))


if __name__ == "__main__":
    unittest.main()
