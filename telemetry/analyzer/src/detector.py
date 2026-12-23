from datetime import datetime, timedelta

def create_finding(rule_id, severity, description, entities, event_ids, start_time, end_time):
    finding = {"RuleId": rule_id, "Severity": severity, "Description": description, "Entities": entities, "EventIds": event_ids, "StartTime": start_time, "EndTime": end_time}
    return finding

def get_event_timestamp(event):
    timestamp = event.get("EventTime", event["TimeGenerated"])
    converted = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    return converted

def group_events(events, fields):
    group = {}
    for event in events:
        values = []
        for field in fields:
            values.append(event.get(field))
        if not all(values):
            continue
        key = tuple(values)
        if key not in group:
            group[key] = []
        group[key].append(event)
    return group

def find_threshold_window(events, threshold, window_minutes):
    ordered = sorted(events, key=get_event_timestamp)
    for i in range(len(ordered) - threshold + 1):
        window = ordered[i:i + threshold]
        start_time = get_event_timestamp(window[0])
        end_time = get_event_timestamp(window[-1])
        total_time = end_time - start_time
        if total_time <= timedelta(minutes=window_minutes):
            return window
    return []

def detect_authentication_failures(events):
    findings = []
    failed_events = []

    for event in  events:
        if event["EventType"] == "Authentication" and event["Action"] == "Login" and event["Result"] == "Failure":
            failed_events.append(event)
    grouped = group_events(failed_events, ("Username", "SourceIP"))
    for key, value in grouped.items():
        window = find_threshold_window(value, 5, 15)
        if window:
            entities = {"Username": key[0], "SourceIP": key[1]}
            support = []
            for line in window:
                support.append(line["EventId"])
            start_time = str(window[0].get("EventTime", window[0]["TimeGenerated"]))
            end_time = str(window[-1].get("EventTime", window[-1]["TimeGenerated"]))
            resulting_finding = create_finding("AUTH-001", "High", "Potential brute-force activity", entities, support, start_time, end_time)
            findings.append(resulting_finding)
    return findings

def detect_network_denials(events):
    findings = []
    denied_events = []

    for event in  events:
        if event["EventType"] == "Network" and event["Action"] == "Connect" and event["Result"] == "Denied":
           denied_events.append(event)
    grouped = group_events(denied_events, ("SourceIP",))
    for key, value in grouped.items():
        window = find_threshold_window(value, 3, 10)
        if window:
            entities = {"SourceIP": key[0]}
            support = []
            for line in window:
                support.append(line["EventId"])
            start_time = str(window[0].get("EventTime", window[0]["TimeGenerated"]))
            end_time = str(window[-1].get("EventTime", window[-1]["TimeGenerated"]))
            resulting_finding = create_finding("NET-001", "Medium", "Repeated network connection denials", entities, support, start_time, end_time)
            findings.append(resulting_finding)
    return findings

def detect_suspicious_endpoint_activity(events):
    findings = []

    for event in events:
        if event["EventType"] == "Endpoint" and event["Severity"] in ("Critical", "High"):
            entities = {
                "DeviceName": event.get("DeviceName"),
                "ProcessName": event.get("ProcessName")
            }
            support = [event["EventId"]]
            start_time = str(event.get("EventTime", event["TimeGenerated"]))
            end_time = start_time
            resulting_finding = create_finding(
                "END-001",
                event["Severity"],
                "Suspicious endpoint activity",
                entities,
                support,
                start_time,
                end_time
            )
            findings.append(resulting_finding)
    return findings

def run_detections(events):
    detections = []
    daf = detect_authentication_failures(events)
    dnd = detect_network_denials(events)
    dtsea = detect_suspicious_endpoint_activity(events)
    detections.extend(daf)
    detections.extend(dnd)
    detections.extend(dtsea)
    return detections