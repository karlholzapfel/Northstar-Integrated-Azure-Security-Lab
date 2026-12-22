import os

from azure.identity import ClientSecretCredential
from azure.mgmt.resource.resources import ResourceManagementClient
from azure.core.exceptions import HttpResponseError


credential = ClientSecretCredential(
    tenant_id=os.environ["AZURE_TENANT_ID"],
    client_id=os.environ["AZURE_CLIENT_ID"],
    client_secret=os.environ["AZURE_CLIENT_SECRET"]
)

client = ResourceManagementClient(
    credential,
    os.environ["AZURE_SUBSCRIPTION_ID"]
)

group_name = "rg-northstar-security"

group = client.resource_groups.get(group_name)

print("PASS | Resource group read permitted")

tags = dict(group.tags or {})
tags["AuthorizationTest"] = "Synthetic"

try:
    client.resource_groups.update(
        group_name,
        {"tags": tags}
    )

except HttpResponseError as error:
    if error.status_code == 403:
        print("PASS | Unauthorized tag modification denied")
        raise SystemExit(0)

    print(f"INCONCLUSIVE | HTTP {error.status_code}")
    raise SystemExit(1)

else:
    print("FAIL | Unauthorized tag modification permitted")
    print("Administrator remediation required")
    raise SystemExit(1)