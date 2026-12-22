import re


ALLOWED_FIELDS = (
    "name",
    "type",
    "location",
    "resource_group"
)

ALLOWED_TAG_VALUES = {
    "Project": {"Northstar"},
    "Environment": {"Lab"},
    "Classification": {"Synthetic"},
    "Lifecycle": {"Temporary"},
    "Department": {
        "Infrastructure",
        "Security",
        "Finance"
    }
}


def sanitize_resource(resource):

    sanitized = {}

    for field in ALLOWED_FIELDS:
        value = resource.get(field)

        if not isinstance(value, str):
            raise ValueError(f"Invalid inventory field: {field}")

        if not re.fullmatch(r"[A-Za-z0-9._/-]{1,128}", value):
            raise ValueError(f"Invalid inventory field: {field}")

        sanitized[field] = value

    sanitized_tags = {}
    tags = resource.get("tags", {})

    if isinstance(tags, dict):
        for key, allowed_values in ALLOWED_TAG_VALUES.items():
            value = tags.get(key)

            if isinstance(value, str) and value in allowed_values:
                sanitized_tags[key] = value

    sanitized["tags"] = sanitized_tags

    return sanitized


def sanitize_inventory(resources):

    return [
        sanitize_resource(resource)
        for resource in resources
    ]