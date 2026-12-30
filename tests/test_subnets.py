import pytest

from src.subnets import smallest_prefix, usable_ips


def test_smallest_prefix():
    assert smallest_prefix(10) == 28
    assert smallest_prefix(200) == 24


def test_too_many_addresses():
    with pytest.raises(ValueError):
        smallest_prefix(100_000)


def test_refuses_a_bad_cidr():
    with pytest.raises(ValueError):
        usable_ips("10.0.1.7/24")
