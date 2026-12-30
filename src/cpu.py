"""CPU requests from pod specs, in millicores."""


def to_millicores(quantity: str) -> int:
    """Turn a Kubernetes CPU quantity into millicores: "250m" is 250, "2" is 2000."""
    if quantity.endswith("m"):
        return int(quantity[:-1])
    return round(float(quantity) * 1000)


def free_on_node(allocatable: str, requests: list[str]) -> int:
    """Millicores that are left on a node after these CPU requests."""
    used = sum(to_millicores(request) for request in requests)
    return to_millicores(allocatable) - used


def fits(request: str, allocatable: str, requests: list[str]) -> bool:
    """Is there room for one more pod?"""
    return to_millicores(request) <= free_on_node(allocatable, requests)
