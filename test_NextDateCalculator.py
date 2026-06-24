import pytest
from NextDateCalculator import NextDateCalculator
class Test_NextDateCalculator:
    def setup_method(self):
        self.date = NextDateCalculator()
    def test_isLeapYear(self):
        assert self.date.is_leap_year(2024) == True
        assert self.date.is_leap_year(800) == True
        assert self.date.is_leap_year(900) == False
        assert self.date.is_leap_year(15) == False
    def test_get_nextDate(self):
        assert self.date.get_next_date(2024, 2, 28) == "2024-02-29"
        assert self.date.get_next_date(2013, 3, 31) == "2013-04-01"
        assert self.date.get_next_date(2014, 12, 31) == "2015-01-01"
    def test_days_in_month(self):
        assert self.date.get_days_in_month(2024, 2) == 29
        assert self.date.get_days_in_month(900, 2) == 28
        assert self.date.get_days_in_month(2023, 3) == 31