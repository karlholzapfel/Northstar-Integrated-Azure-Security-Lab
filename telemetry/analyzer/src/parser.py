import json
import csv

def identify_format(file_path):
    if "." in file_path:
        _, _, extension = file_path.rpartition(".")
        extension = extension.lower()
        if extension in ("json", "csv", "ndjson"):
            return extension
        else:
            raise ValueError("Unsupported File Format!")
    else:
        raise ValueError("No Format Extension Detected!")

def parse_json(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as parsed_json:
        parse_load = json.load(parsed_json)
        if isinstance(parse_load, list):
            return parse_load
        else:
            raise ValueError("Root object is not a list.")

def parse_ndjson(file_path):
    event_list = []
    malformed_events = []
    empty_events = 0
    with open(file_path, "r", encoding="utf-8-sig") as parsed_ndjson:
        for line in parsed_ndjson:
            if line.strip() != "":

                try:
                    parse_load = json.loads(line)
                    event_list.append(parse_load)
                except json.JSONDecodeError as error:
                    malformed_events.append(line)
                    continue
            else:
                empty_events += 1
                continue
        return event_list, malformed_events, empty_events

def parse_csv(file_path):
    event_list = []
    with open(file_path, "r", newline="", encoding="utf-8-sig")  as parsed_csv:
        parsed_csv = csv.DictReader(parsed_csv)
        for line in parsed_csv:
            event_list.append(line)
        return event_list