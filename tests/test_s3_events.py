from src.s3_events import new_objects, object_key


def record(key, event="ObjectCreated:Put"):
    return {"eventName": event, "s3": {"bucket": {"name": "uploads"}, "object": {"key": key}}}


def test_object_key():
    assert object_key(record("reports/2026/december.csv")) == "reports/2026/december.csv"


def test_only_new_objects():
    event = {"Records": [record("a.csv"), record("b.csv", "ObjectRemoved:Delete")]}
    assert new_objects(event) == ["s3://uploads/a.csv"]
