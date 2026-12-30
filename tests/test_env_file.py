import pytest

from src.env_file import parse_env


def test_reads_values():
    assert parse_env("STAGE=dev\nPORT = 8080\n") == {"STAGE": "dev", "PORT": "8080"}


def test_skips_comments_and_empty_lines():
    assert parse_env("# local setup\n\nSTAGE=dev\n") == {"STAGE": "dev"}


def test_line_without_equals():
    with pytest.raises(ValueError):
        parse_env("STAGE")
