import unittest
from datetime import date, datetime
from zoneinfo import ZoneInfo

from kpi.hours import business_seconds
from kpi.report import median, weekly_report
from kpi.weeks import week_start

NY = ZoneInfo("America/New_York")


class KpiTests(unittest.TestCase):
    def test_friday_starts_its_own_week(self):
        self.assertEqual(week_start(date(2027, 1, 8)), date(2027, 1, 8))

    def test_wednesday_belongs_to_the_previous_friday(self):
        self.assertEqual(week_start(date(2027, 1, 13)), date(2027, 1, 8))

    def test_same_day_response(self):
        start = datetime(2027, 1, 12, 10, 0, tzinfo=NY)
        end = datetime(2027, 1, 12, 11, 30, tzinfo=NY)
        self.assertEqual(business_seconds(start, end), 5400)

    def test_saturday_is_not_a_business_day(self):
        start = datetime(2027, 1, 15, 16, 0, tzinfo=NY)
        end = datetime(2027, 1, 16, 12, 0, tzinfo=NY)
        self.assertEqual(business_seconds(start, end), 3600)

    def test_median_of_three(self):
        self.assertEqual(median([30, 10, 20]), 20)

    def test_one_week_report(self):
        tickets = [{
            "created_at": datetime(2027, 1, 12, 10, 0, tzinfo=NY),
            "first_response_at": datetime(2027, 1, 12, 10, 20, tzinfo=NY),
        }]
        self.assertEqual(weekly_report(tickets), [{
            "week": date(2027, 1, 8), "tickets": 1, "responded": 1, "median_response": 1200, "breached": 0,
        }])


if __name__ == "__main__":
    unittest.main()
