import pytest

from src.versions import is_release, newest


def test_is_release():
    assert is_release("v1.9.3")
    assert not is_release("latest")
    assert not is_release("v2.0.0-rc1")


def test_newest_skips_other_tags():
    assert newest(["v1.2.0", "latest", "v1.3.0", "v1.4.0-rc1"]) == "v1.3.0"


def test_no_release():
    with pytest.raises(ValueError):
        newest(["latest"])


def test_newest_compares_numbers_not_strings():
    assert newest(["v1.9.3", "v1.10.0"]) == "v1.10.0"
