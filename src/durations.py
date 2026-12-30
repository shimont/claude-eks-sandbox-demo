"""Timeouts from our config files, such as "90s", "5m", "2h" or "1d"."""

import re

SECONDS = {"s": 1, "m": 60, "h": 3600, "d": 86400}


def to_seconds(text: str) -> int:
    """Turn a duration into seconds."""
    found = re.match(r"(\d+)([smhd])", text)
    if not found:
        raise ValueError(f"not a duration: {text!r}")
    return int(found[1]) * SECONDS[found[2]]


def timed_out(started: float, now: float, timeout: str) -> bool:
    """Has a job that started at this second used up its timeout?"""
    return now - started >= to_seconds(timeout)
