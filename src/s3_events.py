"""Read S3 event notifications, for the upload handler."""

from urllib.parse import unquote_plus


def object_key(record: dict) -> str:
    """The name of the uploaded object, ready for GetObject."""
    return unquote_plus(record["s3"]["object"]["key"])


def new_objects(event: dict) -> list[str]:
    """Every new object in one event, as s3://bucket/key."""
    found = []
    for record in event["Records"]:
        if record["eventName"].startswith("ObjectCreated:"):
            bucket = record["s3"]["bucket"]["name"]
            found.append(f"s3://{bucket}/{object_key(record)}")
    return found
