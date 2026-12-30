import pytest

from src.arns import by_service, parse

QUEUE = "arn:aws:sqs:us-east-1:123456789012:orders"
ROLE = "arn:aws:iam::123456789012:role/deploy"


def test_parse():
    assert parse(QUEUE) == {
        "service": "sqs",
        "region": "us-east-1",
        "account": "123456789012",
        "resource": "orders",
    }


def test_by_service():
    assert by_service([QUEUE, ROLE]) == {"sqs": ["orders"], "iam": ["role/deploy"]}


def test_refuses_other_text():
    with pytest.raises(ValueError):
        parse("orders")


def test_parse_keeps_colons_in_resource():
    arn = "arn:aws:logs:us-east-1:123456789012:log-group:/aws/eks/demo/cluster"
    assert parse(arn)["resource"] == "log-group:/aws/eks/demo/cluster"
