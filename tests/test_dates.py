from datetime import datetime, timedelta

import pytest

from src.dates import parse_iso8601, to_display


def test_parses_date_and_time():
    assert parse_iso8601("2026-10-05T15:30:00") == datetime(2026, 10, 5, 15, 30, 0)


def test_display_format():
    assert to_display(datetime(2026, 10, 5, 15, 30)) == "2026-10-05 15:30"


@pytest.mark.parametrize(
    "value, offset",
    [
        ("2026-10-05T15:30:00+02:00", timedelta(hours=2)),
        ("2026-10-05T15:30:00Z", timedelta(0)),
    ],
)
def test_keeps_timezone(value, offset):
    parsed = parse_iso8601(value)
    assert parsed.utcoffset() == offset
    assert parsed.replace(tzinfo=None) == datetime(2026, 10, 5, 15, 30, 0)
