import json
import csv
from security_checks import check_public_blob_access
from security_checks import check_https_enforcement
from azure_client import get_resource_groups
from sanitization import sanitize_inventory
from pathlib import Path


def display_inventory(resources):

    for resource in resources:
        if not validate_resource(resource):
            continue

        print(f"Resource: {resource['name']}")
        print(f"Location: {resource['location']}")
        print(f"Resource Group: {resource['resource_group']}")
        check_public_blob_access(resource)
        check_https_enforcement(resource)
        print("")



def validate_resource(resource):

    required_fields = [
        "name",
        "type",
        "location",
        "resource_group"
    ]

    for field in required_fields:
        if field not in resource:
            print(field, "is missing from this record.")
            print("")
            return False
        elif not isinstance(resource[field], str):
            print(field, "entered is not a string.")
            print("")
            return False
        elif not resource[field].strip():
            print(field, "contains a no response.")
            print("")
            return False
    return True


def export_inventory_csv(resources):

    with open(
        "inventory/inventory.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fields = [
            "name",
            "type",
            "location",
            "resource_group",
            "tags"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for resource in resources:
            if validate_resource(resource):
                row = resource.copy()
                row["tags"] = json.dumps(row["tags"])
                writer.writerow(row)


def export_inventory_json(resources):

    with open(
        "inventory/inventory.json",
        "w",
        encoding="utf-8"
    ) as file:

        valid_resources = []

        for resource in resources:
            if validate_resource(resource):
                valid_resources.append(resource)

        json.dump(valid_resources, file, indent=4)



def main():

    resources = get_resource_groups()

    sanitized_resources = sanitize_inventory(resources)

    Path("inventory").mkdir(exist_ok=True)

    display_inventory(sanitized_resources)

    export_inventory_csv(sanitized_resources)
    export_inventory_json(sanitized_resources)

    print(f"Total inventory records: {len(resources)}")
    print(f"Sanitized records: {len(sanitized_resources)}")
    print("Inventory reports generated.")



if __name__ == "__main__":
    main()