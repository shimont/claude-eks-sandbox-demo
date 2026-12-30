"""Memory sizes from pod specs, for the weekly capacity report."""

UNITS = {
    "Ki": 1024,
    "Mi": 1024**2,
    "Gi": 1024**3,
    "k": 1000,
    "M": 1000**2,
    "G": 1000**3,
}


def to_bytes(quantity: str) -> int:
    """Turn a Kubernetes memory quantity such as "512Mi" or "1048576" into bytes."""
    for unit, factor in UNITS.items():
        if quantity.endswith(unit):
            return int(float(quantity.removesuffix(unit)) * factor)
    return int(quantity)


def total(quantities: list[str]) -> int:
    """All memory requests of a node together, in bytes."""
    return sum(to_bytes(quantity) for quantity in quantities)
