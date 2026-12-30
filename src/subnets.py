"""Plan AWS subnets: how many addresses are there for nodes and pods?"""

import ipaddress


def usable_ips(cidr: str) -> int:
    """Addresses that you can use in a new AWS subnet with this CIDR."""
    return ipaddress.ip_network(cidr).num_addresses - 5


def smallest_prefix(addresses: int) -> int:
    """The smallest AWS subnet, /28 to /16, with room for this many addresses."""
    for prefix in range(28, 15, -1):
        if usable_ips(f"10.0.0.0/{prefix}") >= addresses:
            return prefix
    raise ValueError(f"too many addresses for one subnet: {addresses}")
