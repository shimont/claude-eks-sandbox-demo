from src.memory import to_bytes, total


def test_reads_binary_units():
    assert to_bytes("512Mi") == 536870912
    assert to_bytes("1.5Gi") == 1610612736


def test_reads_plain_bytes():
    assert to_bytes("1048576") == 1048576


def test_total():
    assert total(["256Mi", "256Mi"]) == 536870912
