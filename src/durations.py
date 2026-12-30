"""Timeouts from our config files, such as "90s", "5m", "2h" or "1d"."""

import re

SECONDS = {"s": 1, "m": 60, "h": 3600, "d": 86400}


def to_seconds(text: str) -> int:
    """Turn a duration into seconds."""
    if not re.fullmatch(r"(\d+[smhd])+", text):
        raise ValueError(f"not a duration: {text!r}")
    return sum(int(n) * SECONDS[unit] for n, unit in re.findall(r"(\d+)([smhd])", text))


def timed_out(started: float, now: float, timeout: str) -> bool:
    """Has a job that started at this second used up its timeout?"""
    return now - started >= to_seconds(timeout)
