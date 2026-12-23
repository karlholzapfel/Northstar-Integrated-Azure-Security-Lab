def count_events(events):
    event_count = len(events)
    return event_count

def count_event_types(events):
    event_types = {}
    for item in events:
        event_type = item["EventType"]
        if event_type in event_types:
            event_types[event_type] += 1
        else:
            event_types[event_type] = 1
    return event_types

def count_event_severity (events):
    count_severity = {"Informational": 0, "Low": 0, "Medium": 0, "High": 0, "Critical": 0}
    for item in events:
        event_severity = item["Severity"]
        count_severity[event_severity] += 1
    return count_severity

def analyze_authentication(events):
    count_auth = {"Total": 0, "Success": 0, "Failure": 0, "Failure_rate": 0}

    for item in events:
        if (
            item["EventType"] == "Authentication"
            and item["Action"] == "Login"
            and item["Result"] in ("Success", "Failure")
        ):
            count_auth[item["Result"]] += 1

    count_auth["Total"] = count_auth["Success"] + count_auth["Failure"]

    if count_auth["Total"] > 0:
        count_auth["Failure_rate"] = round(
            count_auth["Failure"] / count_auth["Total"] * 100, 2
        )
    return count_auth

def analyze_network(events):
    count_network = {"Total": 0, "Allowed": 0, "Denied": 0, "Denial_rate": 0}
    for item in events:
        if item["EventType"] == "Network" and item["Action"] == "Connect" and item["Result"] in ("Allowed", "Denied"):
            net_type = item["Result"]
            count_network[net_type] += 1
    count_network["Total"] = count_network["Allowed"] + count_network["Denied"]
    if count_network["Total"] > 0:
        count_network["Denial_rate"] = round((count_network["Denied"]/count_network["Total"]*100), 2)
    return count_network

def analyze_endpoint(events):
    count_endpoint = {"Total": 0, "Allowed": 0, "Blocked": 0, "Detected": 0}
    for item in events:
        if item["EventType"] == "Endpoint":
            if (item["Action"], item["Result"]) in (
            ("ProcessExecution", "Allowed"),
            ("ProcessExecution", "Blocked"),
            ("MalwareDetection", "Detected")
        ):
                end_type = item["Result"]
                count_endpoint[end_type] += 1
    count_endpoint["Total"] = count_endpoint["Allowed"] + count_endpoint["Blocked"] + count_endpoint["Detected"]
    return count_endpoint

def count_entity_frequency(events, field):
    count_entity = {}
    for item in events:
        entity = item.get(field)
        if entity:
            if entity in count_entity:
                count_entity[entity] += 1
            else:
                count_entity[entity] = 1
    return count_entity