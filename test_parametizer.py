import pytest
from NextDateCalculator import NextDateCalculator

class Test_NextDateCalculator:
    def setup_method(self):
        self.date = NextDateCalculator()

    @pytest.mark.parametrize("year, expected", [
        (2024, True),
        (800, True),
        (900, False),
        (15, False)
    ])
    def test_isLeapYear(self, year, expected):
        assert self.date.is_leap_year(year) == expected

    @pytest.mark.parametrize("year, month, day, expected", [
        (2024, 2, 28, "2024-02-29"),
        (2013, 3, 31, "2013-04-01"),
        (2014, 12, 31, "2015-01-01")
    ])
    def test_get_nextDate(self, year, month, day, expected):
        assert self.date.get_next_date(year, month, day) == expected

    @pytest.mark.parametrize("year, month, expected", [
        (2024, 2, 29),
        (900, 2, 28),
        (2023, 3, 31)
    ])
    def test_days_in_month(self, year, month, expected):
        assert self.date.get_days_in_month(year, month) == expected