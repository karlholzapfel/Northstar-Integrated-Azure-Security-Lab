import json

def sanitize_terminal(value):
    return "".join(
        character if character.isprintable() else repr(character)[1:-1]
        for character in str(value)
    )

def sanitize_markdown(value):
    value = sanitize_terminal(value)
    characters = r"\`*_{}[]<>()#+-.!|&~"

    return "".join(
        "\\" + character if character in characters else character
        for character in value
    )

def print_terminal_report(report):
    print("=" * 60)
    print("NORTHSTAR FINANCIAL SERVICES".center(60))
    print("SECURITY LOG ANALYSIS REPORT".center(60))
    print("=" * 60)

    for key, value in report["Metadata"].items():
        print(f"{sanitize_terminal(key):<25} : {sanitize_terminal(value)}")
    print(f"Total Findings: {report['Detection']['TotalFindings']}")

    print("\n" + "-" * 60)
    print("VALIDATION SUMMARY".center(60))
    print("-" * 60)
    for key, value in report["Validation"].items():
        print(f"{sanitize_terminal(key):<25} : {sanitize_terminal(value)}")

    print("\n" + "-" * 60)
    print("AUTHENTICATION SUMMARY".center(60))
    print("-" * 60)
    for key, value in report["Analysis"]["Authentication"].items():
        print(f"{sanitize_terminal(key):<25} : {sanitize_terminal(value)}")

    print("\n" + "-" * 60)
    print("EVENT TYPES SUMMARY".center(60))
    print("-" * 60)
    print(f"Total Events: {report['Analysis']['TotalEvents']}")
    for key, value in report["Analysis"]["EventTypes"].items():
        print(f"{sanitize_terminal(key):<25} : {sanitize_terminal(value)}")

    print("\n" + "-" * 60)
    print("SEVERITY SUMMARY".center(60))
    print("-" * 60)
    for key, value in report["Analysis"]["Severity"].items():
        print(f"{sanitize_terminal(key):<25} : {sanitize_terminal(value)}")

    print("\n" + "-" * 60)
    print("NETWORK SUMMARY".center(60))
    print("-" * 60)
    for key, value in report["Analysis"]["Network"].items():
        print(f"{sanitize_terminal(key):<25} : {sanitize_terminal(value)}")

    print("\n" + "-" * 60)
    print("ENDPOINT SUMMARY".center(60))
    print("-" * 60)
    for key, value in report["Analysis"]["Endpoint"].items():
        print(f"{sanitize_terminal(key):<25} : {sanitize_terminal(value)}")

    print("\n" + "-" * 60)
    print("SECURITY FINDINGS".center(60))
    print("-" * 60)
    for finding in report["Detection"]["Findings"]:
        print(f"\n[{sanitize_terminal(finding['Severity'])}] {sanitize_terminal(finding['RuleId'])}")
        print(sanitize_terminal(finding["Description"]))
        print(f"Entities: {sanitize_terminal(finding['Entities'])}")
        print(f"Event IDs: {sanitize_terminal(finding['EventIds'])}")
        print(f"Start Time: {sanitize_terminal(finding['StartTime'])}")
        print(f"End Time: {sanitize_terminal(finding['EndTime'])}")

    print("\n" + "-" * 60)
    print("ENTITY FREQUENCY".center(60))
    print("-" * 60)
    for field, entities in report["Analysis"]["EntityFrequency"].items():
        print(f"\n{sanitize_terminal(field)}:")
        for entity, count in entities.items():
            print(f"    {sanitize_terminal(entity)}: {count}")

    print("=" * 60)

def export_json_report(report, output_path):
    with open(output_path, "x", encoding="utf-8") as output_file:
        json.dump(report, output_file, indent=4)

def export_markdown_report(report, output_path):
    lines = [
        "# Northstar Financial Services",
        "## Security Log Analysis Report",
        "",
        "## Report Metadata",
        ""
    ]

    for key, value in report["Metadata"].items():
        lines.append(f"- **{key}:** {sanitize_markdown(value)}")

    lines.append("\n## Validation Summary\n")

    for key, value in report["Validation"].items():
        lines.append(f"- **{key}:** {sanitize_markdown(value)}")

    lines.append("\n## Analysis Summary\n")
    lines.append(f"**Total Events:** {report['Analysis']['TotalEvents']}")

    sections = {
        "EventTypes": "Event Distribution",
        "Severity": "Severity Distribution",
        "Authentication": "Authentication Summary",
        "Network": "Network Summary",
        "Endpoint": "Endpoint Summary"
    }

    for key, title in sections.items():
        lines.append(f"\n### {title}\n")
        lines.append("| Metric | Value |")
        lines.append("|---|---:|")

        for metric, value in report["Analysis"][key].items():
            lines.append(f"| {sanitize_markdown(metric)} | {sanitize_markdown(value)} |")

    lines.append("\n## Security Findings\n")
    lines.append(f"**Total Findings:** {report['Detection']['TotalFindings']}")

    if not report["Detection"]["Findings"]:
        lines.append("\nNo security findings detected.")

    for finding in report["Detection"]["Findings"]:
        lines.append(f"\n### {finding['RuleId']} - {finding['Severity']}\n")
        lines.append(finding["Description"])
        lines.append("\n**Affected Entities:**")

        for entity, value in finding["Entities"].items():
            lines.append(f"- {entity}: {sanitize_markdown(value)}")

        lines.append("\n**Supporting Event IDs:**")

        for event_id in finding["EventIds"]:
            lines.append(f"- {sanitize_markdown(event_id)}")

        lines.append(f"\n- **Start Time:** {finding['StartTime']}")
        lines.append(f"- **End Time:** {finding['EndTime']}")

    lines.append("\n## Entity Frequency\n")

    for field, entities in report["Analysis"]["EntityFrequency"].items():
        lines.append(f"\n### {field}\n")
        lines.append("| Entity | Count |")
        lines.append("|---|---:|")

        for entity, count in entities.items():
            lines.append(f"| {sanitize_markdown(entity)} | {count} |")

    with open(output_path, "x", encoding="utf-8") as output_file:
        output_file.write("\n".join(lines))