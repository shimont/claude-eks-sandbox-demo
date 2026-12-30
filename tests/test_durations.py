import pytest

from src.durations import timed_out, to_seconds


def test_reads_every_unit():
    assert to_seconds("90s") == 90
    assert to_seconds("5m") == 300
    assert to_seconds("2h") == 7200
    assert to_seconds("1d") == 86400


def test_refuses_other_text():
    with pytest.raises(ValueError):
        to_seconds("soon")


def test_timed_out():
    assert timed_out(started=0, now=300, timeout="5m")
    assert not timed_out(started=0, now=299, timeout="5m")


def test_adds_up_combined_units():
    assert to_seconds("1h30m") == 5400
