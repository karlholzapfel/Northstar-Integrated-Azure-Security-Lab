import json
from datetime import datetime, timezone
from jsonschema import Draft202012Validator, FormatChecker

def load_schema(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as schema_file:
        schema = json.load(schema_file)
    return Draft202012Validator(
        schema,
        format_checker=FormatChecker()
    )

def normalize_csv(event):
    normalized = event.copy()

    nullable_fields = (
        "Username", "DeviceName", "SourceIP",
        "DestinationIP", "DestinationPort",
        "Protocol", "ProcessName"
    )

    for field in normalized:
        if field in nullable_fields:
            if normalized[field] == "":
                normalized[field] = None

        if field == "DestinationPort":
            if normalized[field] is not None:
                try:
                    normalized[field] = int(normalized[field])
                except ValueError:
                    pass
    return normalized

def normalize_timestamps(event):
    normalized = event.copy()

    for field in ("TimeGenerated", "EventTime"):
        if field in normalized:
            timestamp = datetime.fromisoformat(
                normalized[field].replace("Z", "+00:00")
            )

            if timestamp.tzinfo is None:
                raise ValueError("Timestamp missing timezone")

            normalized[field] = timestamp.astimezone(
                timezone.utc
            ).isoformat().replace("+00:00", "Z")

    return normalized

def validate_events(events, validator, file_format):
    valid_events = []
    invalid_events = []
    duplicate_events = []
    seen_ids = set()

    for event in events:
        if not isinstance(event, dict):
            invalid_events.append(event)
            continue

        normalized = event.copy()

        if file_format == "csv":
            normalized = normalize_csv(normalized)

        if not validator.is_valid(normalized):
            invalid_events.append(event)
            continue

        try:
            normalized = normalize_timestamps(normalized)
        except (ValueError, TypeError, AttributeError):
            invalid_events.append(event)
            continue

        event_id = normalized["EventId"]

        if event_id in seen_ids:
            duplicate_events.append(event)
            continue

        valid_events.append(normalized)
        seen_ids.add(event_id)

    return valid_events, invalid_events, duplicate_events