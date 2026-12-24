import argparse
import json
from pathlib import Path


def load_inventory(path):
    records = json.loads(
        Path(path).read_text(encoding="utf-8-sig")
    )

    inventory = {}

    for record in records:
        key = (
            record["resource_group"].lower(),
            record["type"].lower(),
            record["name"].lower()
        )

        if key in inventory:
            raise ValueError(f"Duplicate resource identity: {key}")

        inventory[key] = record

    return inventory


def compare_inventory(baseline, current):
    added = current.keys() - baseline.keys()
    removed = baseline.keys() - current.keys()
    shared = baseline.keys() & current.keys()

    modified = []

    for key in sorted(shared):
        if baseline[key] != current[key]:
            modified.append({
                "before": baseline[key],
                "after": current[key]
            })

    return {
        "baseline_count": len(baseline),
        "current_count": len(current),
        "added": [current[key] for key in sorted(added)],
        "removed": [baseline[key] for key in sorted(removed)],
        "modified": modified
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--current", required=True)
    args = parser.parse_args()

    baseline = load_inventory(args.baseline)
    current = load_inventory(args.current)

    report = compare_inventory(baseline, current)

    print(json.dumps(report, indent=4))


if __name__ == "__main__":
    main()