from src.cpu import fits, free_on_node, to_millicores


def test_reads_millicores_and_whole_cpus():
    assert to_millicores("250m") == 250
    assert to_millicores("2") == 2000


def test_free_on_node():
    assert free_on_node("4", ["500m", "1"]) == 2500


def test_fits():
    assert fits("2", "4", ["1", "500m"])
    assert not fits("3", "4", ["1", "500m"])


def test_reads_fractional_cpus():
    assert to_millicores("1.5") == 1500
    assert free_on_node("4", ["1.5", "1.5"]) == 1000
