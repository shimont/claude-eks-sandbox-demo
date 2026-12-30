"""Read .env files, for the local test setup."""


def parse_env(text: str) -> dict[str, str]:
    """Turn KEY=value lines into a dict. Empty lines and # comments are skipped."""
    values = {}
    for number, line in enumerate(text.splitlines(), start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"line {number} has no =")
        parts = line.split("=", 1)
        values[parts[0].strip()] = parts[1].strip()
    return values
