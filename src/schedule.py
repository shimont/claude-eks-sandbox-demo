"""On which day does a weekly CronJob run next? Used for the on-call calendar."""

from datetime import date, timedelta


def weekday_matches(field: str, day: date) -> bool:
    """Check the last field of a cron schedule: "*", "1", "0,3" or "1-5"."""
    if field == "*":
        return True
    for part in field.split(","):
        first, _, last = part.partition("-")
        if int(first) <= day.isoweekday() % 7 <= int(last or first):
            return True
    return False


def next_day(schedule: str, start: date) -> date:
    """The first day, from start on, on which a schedule like "0 3 * * 1" runs."""
    _minute, _hour, month_day, month, weekday = schedule.split()
    if (month_day, month) != ("*", "*"):
        raise ValueError("only daily and weekly schedules are supported")
    for offset in range(7):
        day = start + timedelta(days=offset)
        if weekday_matches(weekday, day):
            return day
    raise ValueError(f"no such weekday: {weekday!r}")
