import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SOURCE = ROOT / "ingestion/sample-data/processed/normalized-events.ndjson"
OUTPUT = ROOT / "kql/normalized-events.kql"

FIELDS = [
    ("EventId", "string"),
    ("EventTime", "datetime"),
    ("EventType", "string"),
    ("Username", "string"),
    ("SourceIP", "string"),
    ("DestinationIP", "string"),
    ("DestinationPort", "long"),
    ("Result", "string"),
    ("DeviceName", "string"),
    ("Severity", "string"),
    ("Action", "string"),
    ("ProcessName", "string"),
]


def convert_value(value, data_type):
    if data_type == "string":
        if value is None:
            return '""'
        if not isinstance(value, str):
            raise ValueError("Expected string")
        return json.dumps(value, ensure_ascii=False)

    if data_type == "datetime":
        return f"datetime({value})"

    if data_type == "long":
        if value is None:
            return "long(null)"
        if type(value) is not int:
            raise ValueError("Expected integer")
        return str(value)

    raise ValueError(f"Unsupported type: {data_type}")


events = [
    json.loads(line)
    for line in SOURCE.read_text(encoding="utf-8").splitlines()
]

schema = ", ".join(
    f"{name}:{data_type}" for name, data_type in FIELDS
)

rows = [
    "    " + ", ".join(
        convert_value(event.get(name), data_type)
        for name, data_type in FIELDS
    )
    for event in events
]

query = (
    f"let BaselineEvents = datatable({schema})[\n"
    + ",\n".join(rows)
    + "\n];\n"
    + 'let AuthEvents = BaselineEvents | where EventType == "Authentication";\n'
    + 'let NetworkEvents = BaselineEvents | where EventType == "Network";\n'
)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(query, encoding="utf-8")

print(f"Source records: {len(events)}")
print(f"Converted rows: {len(rows)}")
print(f"Projected fields: {len(FIELDS)}")
print(f"Output: {OUTPUT}")