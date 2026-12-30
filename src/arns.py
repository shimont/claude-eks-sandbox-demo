"""Take ARNs apart, for the tagging report."""


def parse(arn: str) -> dict[str, str]:
    """Split an ARN into service, region, account and resource."""
    parts = arn.split(":", 5)
    if len(parts) < 6 or parts[0] != "arn":
        raise ValueError(f"not an ARN: {arn!r}")
    return {
        "service": parts[2],
        "region": parts[3],
        "account": parts[4],
        "resource": parts[5],
    }


def by_service(arns: list[str]) -> dict[str, list[str]]:
    """The resources in a list of ARNs, grouped by AWS service."""
    groups: dict[str, list[str]] = {}
    for arn in arns:
        fields = parse(arn)
        groups.setdefault(fields["service"], []).append(fields["resource"])
    return groups
