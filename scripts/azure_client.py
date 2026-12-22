import os

from azure.identity import ClientSecretCredential
from azure.mgmt.resource.resources import ResourceManagementClient


def get_resource_groups():
    credential = ClientSecretCredential(
        tenant_id=os.environ["AZURE_TENANT_ID"],
        client_id=os.environ["AZURE_CLIENT_ID"],
        client_secret=os.environ["AZURE_CLIENT_SECRET"]
    )

    client = ResourceManagementClient(
        credential,
        os.environ["AZURE_SUBSCRIPTION_ID"]
    )

    group_names = [
        "rg-northstar-infrastructure",
        "rg-northstar-security",
        "rg-northstar-finance"
    ]

    inventory = []

    for name in group_names:
        group = client.resource_groups.get(name)

        inventory.append({
            "name": group.name,
            "type": "Microsoft.Resources/resourceGroups",
            "location": group.location,
            "resource_group": group.name,
            "tags": group.tags or {}
        })
        for resource in client.resources.list_by_resource_group(name):
            inventory.append({
                "name": resource.name,
                "type": resource.type,
                "location": resource.location,
                "resource_group": name,
                "tags": resource.tags or {}
            })

    return inventory


if __name__ == "__main__":
    groups = get_resource_groups()

    for group in groups:
        print(group)

    print(f"\nInventory records retrieved: {len(groups)}")