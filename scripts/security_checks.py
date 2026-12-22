def check_public_blob_access(resource):

    if resource.get("type", "").lower() != "microsoft.storage/storageaccounts":
        return

    value = resource.get("allow_blob_public_access")

    if value is True:
        print("WARNING: Public blob access is permitted.")
    elif value is False:
        print("PASS: Public blob access is disabled.")
    else:
        print("NOT ASSESSED: Public blob access.")


def check_https_enforcement(resource):

    if resource.get("type", "").lower() != "microsoft.storage/storageaccounts":
        return

    value = resource.get("supports_https_traffic_only")

    if value is False:
        print("WARNING: HTTPS-only traffic is not enforced.")
    elif value is True:
        print("PASS: HTTPS-only traffic is enforced.")
    else:
        print("NOT ASSESSED: HTTPS enforcement.")
