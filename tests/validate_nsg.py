import csv
import ipaddress
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

NSG_RULES_FILE = PROJECT_ROOT / "configurations" / "nsg-rules.csv"
TEST_MATRIX_FILE = PROJECT_ROOT / "tests" / "connectivity-test-matrix.csv"
INVENTORY_FILE = PROJECT_ROOT / "inventory" / "network-inventory.json"

required_test_fields = [
    "test_id",
    "source_ip",
    "destination_ip",
    "protocol",
    "destination_port",
    "expected_result"
]

required_rule_fields= [
    "nsg",
    "rule_name",
    "priority",
    "direction",
    "source",
    "destination",
    "protocol",
    "destination_port",
    "action"
]


def load_csv(file_path):
    with open(file_path, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return list(reader)

def load_json(file_path):
    with open(file_path, mode="r", encoding="utf-8-sig") as file:
        data = json.load(file)
        return data

def ip_matches_network(ip, network):
    if network == "*":
        return True
    if network.lower() == "internet":
        documentation_network = ipaddress.ip_network("198.51.100.0/24")
        return ipaddress.ip_address(ip) in documentation_network

    ip_address = ipaddress.ip_address(ip)
    cidr_range = ipaddress.ip_network(network)
    in_cidr = False
    if ip_address in cidr_range:
        in_cidr = True
    return in_cidr

def rule_matches(rule, test):
    is_rule = False
    rule_protocol = rule["protocol"].lower()
    test_protocol = test["protocol"].lower()

    rule_dst = rule["destination_port"].lower()
    test_dst = test["destination_port"].lower()

    src_ip = test["source_ip"]
    src_network = rule["source"]
    source_matches = ip_matches_network(src_ip, src_network)

    dst_ip = test["destination_ip"]
    dst_network = rule["destination"]
    destination_matches = ip_matches_network(dst_ip, dst_network)

    if (rule_protocol == test_protocol or rule_protocol == "*") and (rule_dst == test_dst or rule_dst == "*") and source_matches and destination_matches:
        is_rule = True
    return is_rule

def find_destination_nsg(destination_ip, inventory):
    subnets = inventory["vnet"]["subnets"]
    for subnet_a in subnets:
        if ip_matches_network(destination_ip, subnet_a["address_prefix"]):
            subnet_nsg = subnet_a["nsg"]
            return subnet_nsg
    return None

def validate_ip(ip):
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False

def validate_nsg_rule(rule):
    missing_rule = validate_required_fields(rule, required_rule_fields)
    if missing_rule is not None:
        print('Error! Rule "', missing_rule, '" is missing:', rule.get("nsg", "Unknown NSG"))
        return False

    try:
        priority = int(rule["priority"])
        if not 100 <= priority <= 4096:
            print("Priority is outside of acceptable range.")
            return False
    except ValueError:
        print("Error! Priority must be an integer.")
        return False

    if rule["destination_port"] != "*":
        try:
            dst_port = int(rule["destination_port"])
            if not 0 <= dst_port <= 65535:
                print("destination_port is outside of acceptable range.")
                return False
        except ValueError:
            print("destination_port must be an integer.")
            return False

    if rule["protocol"].lower() not in ["udp", "tcp", "*"]:
        print("Invalid protocol")
        return False

    if rule["action"].lower() not in ["allow", "deny"]:
        print("Invalid action")
        return False

    if rule["direction"].lower() not in ["inbound", "outbound"]:
        print("Invalid direction")
        return False

    if rule["source"] != "*" and rule["source"].lower() != "internet":
        try:
            src_net =  ipaddress.ip_network(rule["source"])
        except ValueError:
            print("Source network is an invalid network address.")
            return False

    if rule["destination"] != "*":
        try:
            dst_net =  ipaddress.ip_network(rule["destination"])
        except ValueError:
            print("Destination network is an invalid network address.")
            return False
    return True

def validate_required_fields(record, required_fields):
    for field in required_fields:
        if record.get(field) is None or record.get(field).strip() == "":
            missing_field = field
            return missing_field
    return None

def evaluate_connection(test, rules, inventory):
    missing_field = validate_required_fields(test, required_test_fields)
    if missing_field is not None:
        print("Error!", missing_field, "field is missing. Test ID:", test.get("test_id", "Unknown test"))
        return "ERROR"

    if not validate_ip(test["source_ip"]):
        message = f"{test['test_id']} ERROR: Invalid source_ip: {test["source_ip"]}"
        print(message)
        return "ERROR"
    if not validate_ip(test["destination_ip"]):
        message = f"{test['test_id']} ERROR: Invalid destination_ip: {test["destination_ip"]}"
        print(message)
        return "ERROR"

    destination_nsg = find_destination_nsg(
        test["destination_ip"], inventory
    )
    if destination_nsg is None:
        return "ERROR"
    
    applicable_rules = []
    for items in rules:
        if items["nsg"] == destination_nsg and items["direction"].lower() == "inbound":
            applicable_rules.append(items)

    sorted_rules = sorted(applicable_rules, key=lambda rule: int(rule["priority"]))
    for item in sorted_rules:
        if rule_matches(item, test):
            return item["action"]
    return "ERROR"



if __name__ == "__main__":
    rules = load_csv(NSG_RULES_FILE)
    tests = load_csv(TEST_MATRIX_FILE)
    inventory = load_json(INVENTORY_FILE)

    for rule in rules:
        if not validate_nsg_rule(rule):
            raise SystemExit(1)

    passed = 0
    failed = 0
    errors = 0

    for test in tests:
        actual = evaluate_connection(test, rules, inventory)
        expected = test.get("expected_result", "Unknown")

        if actual == "ERROR":
            result = "ERROR"
            errors += 1

        elif actual.lower() == expected.lower():
            result = "PASS"
            passed += 1

        else:
            result = "FAIL"
            failed += 1

        print(
            test.get("test_id", "Unknown test"),
            result,
            "Expected:", expected,
            "Actual:", actual
        )

    print("\nNetwork Validation Summary")
    print(f"Total tests: {len(tests)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Errors: {errors}")

    if not tests or failed or errors:
        raise SystemExit(1)

    raise SystemExit(0)
