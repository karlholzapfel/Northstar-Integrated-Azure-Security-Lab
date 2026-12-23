import argparse
import sys
from datetime import datetime, timezone

from src.reporter import (
    print_terminal_report,
    export_json_report,
    export_markdown_report
)

from src.parser import (
    identify_format,
    parse_json,
    parse_csv,
    parse_ndjson
)

from src.validator import (
    load_schema,
    validate_events
)

from src.analyzer import (
    count_events,
    count_event_types,
    count_event_severity,
    analyze_authentication,
    analyze_network,
    analyze_endpoint,
    count_entity_frequency
)

from src.detector import run_detections

def process_input(file_path):
    file_format = identify_format(file_path)
    malformed_records = []
    empty_records = 0
    if file_format == "csv":
        events = parse_csv(file_path)
    elif file_format == "json":
        events = parse_json(file_path)
    else:
        events, malformed_records, empty_records = parse_ndjson(file_path)
    return events, file_format, malformed_records, empty_records

def build_analysis(events):
    analysis = {
    "TotalEvents": count_events(events),
    "EventTypes": count_event_types(events),
    "Severity": count_event_severity(events),
    "Authentication": analyze_authentication(events),
    "Network": analyze_network(events),
    "Endpoint": analyze_endpoint(events),
    "EntityFrequency": {
        "Username": count_entity_frequency(events, "Username"),
        "DeviceName": count_entity_frequency(events, "DeviceName"),
        "SourceIP": count_entity_frequency(events, "SourceIP"),
        "DestinationIP": count_entity_frequency(events, "DestinationIP"),
        "ProcessName": count_entity_frequency(events, "ProcessName")
    }
}
    return analysis

def build_report(file_path, schema_path):
    events, file_format, malformed_records, empty_records = process_input(file_path)
    validator = load_schema(schema_path)
    valid_events, invalid_events, duplicate_events = validate_events(events, validator, file_format)
    analysis = build_analysis(valid_events)
    findings = run_detections(valid_events)
    generated_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    report = {
        "Metadata": {
            "InputFile": file_path,
            "InputFormat": file_format,
            "GeneratedAt": generated_at
        },
        "Validation": {
            "TotalRecords": len(events) + len(malformed_records),
	        "ValidEvents":	len(valid_events),
	        "InvalidEvents":	len(invalid_events),
	        "DuplicateEvents":	len(duplicate_events),
	        "MalformedRecords":	len(malformed_records),
	        "EmptyRecords":	empty_records
        },
        "Analysis": analysis,
        "Detection": {
            "TotalFindings": len(findings),
	        "Findings":	findings
        }
    }

    return report

def parse_arguments():
    parser = argparse.ArgumentParser(
    description="Security Log Analyzer"
)
    parser.add_argument(
    "--input",
    required=True,
    help="Path to the input security telemetry file"
)
    parser.add_argument(
    "--schema",
    required=False,
    default="schemas/event-schema.json",
    help="Schema used for validation."
)
    parser.add_argument(
    "--format",
    required=False,
    default="terminal",
    choices=("terminal", "json", "markdown"),
    help="Report format."
)
    parser.add_argument(
    "--output",
    required=False,
    help="Report destination"
)
    return parser.parse_args()

def main():
    args = parse_arguments()

    if args.format in ("json", "markdown") and not args.output:
        print("Error: An output destination is required.", file=sys.stderr)
        return 1

    try:
        report = build_report(args.input, args.schema)

        if args.format == "terminal":
            print_terminal_report(report)

        elif args.format == "json":
            export_json_report(report, args.output)
            print(f"JSON report exported to: {args.output}")

        elif args.format == "markdown":
            export_markdown_report(report, args.output)
            print(f"Markdown report exported to: {args.output}")

    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())