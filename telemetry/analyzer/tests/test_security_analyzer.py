import unittest
import json
import tempfile
from pathlib import Path

from src.main import build_report
from src.parser import identify_format, parse_ndjson
from src.analyzer import (
    analyze_authentication,
    analyze_network,
    analyze_endpoint
)
from src.reporter import (
    sanitize_terminal,
    sanitize_markdown,
    export_json_report,
    export_markdown_report
)


class TestSecurityAnalyzer(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.schema = "schemas/event-schema.json"
        cls.report = build_report(
            "sample-data/security-events.json",
            cls.schema
        )

    def test_supported_formats(self):
        for extension in ("json", "csv", "ndjson"):
            self.assertEqual(
                identify_format(f"events.{extension}"),
                extension
            )

    def test_unsupported_format(self):
        with self.assertRaises(ValueError):
            identify_format("events.xml")

    def test_baseline_validation(self):
        validation = self.report["Validation"]
        self.assertEqual(validation["TotalRecords"], 100)
        self.assertEqual(validation["ValidEvents"], 100)
        self.assertEqual(validation["InvalidEvents"], 0)
        self.assertEqual(validation["DuplicateEvents"], 0)

    def test_event_distribution(self):
        self.assertEqual(
            self.report["Analysis"]["EventTypes"],
            {
                "Authentication": 40,
                "Network": 35,
                "Endpoint": 25
            }
        )

    def test_severity_distribution(self):
        self.assertEqual(
            self.report["Analysis"]["Severity"],
            {
                "Informational": 89,
                "Low": 0,
                "Medium": 5,
                "High": 5,
                "Critical": 1
            }
        )

    def test_authentication_metrics(self):
        auth = self.report["Analysis"]["Authentication"]
        self.assertEqual(auth["Success"], 28)
        self.assertEqual(auth["Failure"], 12)
        self.assertEqual(auth["Failure_rate"], 30.0)

    def test_network_metrics(self):
        network = self.report["Analysis"]["Network"]
        self.assertEqual(network["Allowed"], 26)
        self.assertEqual(network["Denied"], 9)
        self.assertEqual(network["Denial_rate"], 25.71)

    def test_endpoint_metrics(self):
        endpoint = self.report["Analysis"]["Endpoint"]
        self.assertEqual(endpoint["Allowed"], 23)
        self.assertEqual(endpoint["Blocked"], 1)
        self.assertEqual(endpoint["Detected"], 1)

    def test_detection_count(self):
        self.assertEqual(
            self.report["Detection"]["TotalFindings"], 4
        )

    def test_detection_evidence(self):
        expected = {
            ("AUTH-001", (
                "AUTH-0035", "AUTH-0036", "AUTH-0037",
                "AUTH-0038", "AUTH-0039"
            )),
            ("NET-001", (
                "NET-0033", "NET-0034", "NET-0035"
            )),
            ("END-001", ("END-0024",)),
            ("END-001", ("END-0025",))
        }

        actual = {
            (finding["RuleId"], tuple(finding["EventIds"]))
            for finding in self.report["Detection"]["Findings"]
        }

        self.assertEqual(actual, expected)

    def test_cross_format_consistency(self):
        for extension in ("csv", "ndjson"):
            report = build_report(
                f"sample-data/security-events.{extension}",
                self.schema
            )

            self.assertEqual(
                report["Validation"],
                self.report["Validation"]
            )
            self.assertEqual(
                report["Analysis"],
                self.report["Analysis"]
            )
            self.assertEqual(
                report["Detection"],
                self.report["Detection"]
            )

    def test_empty_dataset(self):
        report = build_report(
            "sample-data/empty-events.json", self.schema
        )

        self.assertEqual(report["Validation"]["ValidEvents"], 0)
        self.assertEqual(report["Analysis"]["TotalEvents"], 0)
        self.assertEqual(report["Detection"]["TotalFindings"], 0)

    def test_duplicate_events(self):
        report = build_report(
            "sample-data/duplicate-events.json", self.schema
        )

        self.assertEqual(report["Validation"]["ValidEvents"], 2)
        self.assertEqual(report["Validation"]["DuplicateEvents"], 1)

    def test_malformed_events(self):
        report = build_report(
            "sample-data/malformed-events.json", self.schema
        )

        self.assertEqual(report["Validation"]["ValidEvents"], 1)
        self.assertEqual(report["Validation"]["InvalidEvents"], 2)

    def test_missing_optional_fields(self):
        report = build_report(
            "sample-data/missing-optional-fields.json",
            self.schema
        )

        self.assertEqual(report["Validation"]["ValidEvents"], 1)

    def test_unexpected_results(self):
        auth = [{
            "EventType": "Authentication",
            "Action": "Login",
            "Result": "Timeout"
        }]

        network = [{
            "EventType": "Network",
            "Action": "Connect",
            "Result": "Timeout"
        }]

        endpoint = [{
            "EventType": "Endpoint",
            "Action": "MalwareDetection",
            "Result": "Allowed"
        }]

        self.assertEqual(analyze_authentication(auth)["Total"], 0)
        self.assertEqual(analyze_network(network)["Total"], 0)
        self.assertEqual(analyze_endpoint(endpoint)["Total"], 0)

    def test_terminal_sanitization(self):
        self.assertEqual(
            sanitize_terminal("admin\n\x1b[31m"),
            r"admin\n\x1b[31m"
        )

    def test_markdown_sanitization(self):
        self.assertEqual(
            sanitize_markdown("admin|**Fake Finding**"),
            r"admin\|\*\*Fake Finding\*\*"
        )

    def test_ndjson_parsing_errors(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.ndjson"

            path.write_text(
                '{"EventId": "TEST-001"}\n'
                'invalid json\n\n',
                encoding="utf-8"
            )

            events, malformed, empty = parse_ndjson(str(path))

            self.assertEqual(len(events), 1)
            self.assertEqual(len(malformed), 1)
            self.assertEqual(empty, 1)

    def test_json_export(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"

            export_json_report(self.report, path)

            with open(path, encoding="utf-8") as output:
                exported = json.load(output)

            self.assertEqual(exported, self.report)

    def test_markdown_export(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.md"

            export_markdown_report(self.report, path)
            content = path.read_text(encoding="utf-8")

            self.assertEqual(
                content.splitlines().count("## Security Findings"),
                1
            )
            self.assertIn("Potential brute-force activity", content)
            self.assertIn("Repeated network connection denials", content)
            self.assertIn("Suspicious endpoint activity", content)

    def test_overwrite_protection(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"

            export_json_report(self.report, path)

            with self.assertRaises(FileExistsError):
                export_json_report(self.report, path)


if __name__ == "__main__":
    unittest.main()