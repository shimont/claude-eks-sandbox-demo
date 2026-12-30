"""Find the newest release tag, for the deploy script."""


def is_release(tag: str) -> bool:
    """True for "v1.9.3", False for "latest" or "v2.0.0-rc1"."""
    numbers = tag.removeprefix("v").split(".")
    return len(numbers) == 3 and all(number.isdigit() for number in numbers)


def newest(tags: list[str]) -> str:
    """The newest release in a list of git tags. Everything else is skipped."""
    releases = [tag for tag in tags if is_release(tag)]
    if not releases:
        raise ValueError("no release tag found")
    return max(releases, key=lambda tag: [int(n) for n in tag.removeprefix("v").split(".")])
