"""Wait and try again when an API is busy."""

import time


def delays(attempts: int, base: float = 1, cap: float = 30) -> list[float]:
    """Seconds to wait before each retry. It doubles every time, up to cap."""
    return [min(base, cap) * 2**attempt for attempt in range(attempts)]


def call(action, retries: int = 5, sleep=time.sleep):
    """Run action. After a ConnectionError, wait and run it again."""
    for delay in delays(retries):
        try:
            return action()
        except ConnectionError:
            sleep(delay)
    return action()
