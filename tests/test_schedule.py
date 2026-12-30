from datetime import date

import pytest

from src.schedule import next_day


def test_daily_job_runs_today():
    assert next_day("0 3 * * *", date(2027, 1, 6)) == date(2027, 1, 6)


def test_weekday_range_includes_wednesday():
    assert next_day("0 8 * * 1-5", date(2027, 1, 6)) == date(2027, 1, 6)


def test_monthly_schedule_is_not_supported():
    with pytest.raises(ValueError):
        next_day("0 3 1 * *", date(2027, 1, 6))


def test_monday_schedule_runs_on_monday():
    assert next_day("0 3 * * 1", date(2027, 1, 6)) == date(2027, 1, 11)
