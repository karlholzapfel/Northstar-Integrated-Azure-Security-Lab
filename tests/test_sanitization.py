import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "scripts")
)

from sanitization import sanitize_resource


class TestSanitization(unittest.TestCase):

    def setUp(self):
        self.resource = {
            "name": "northstar-test-01",
            "type": "Microsoft.Storage/storageAccounts",
            "location": "eastus",
            "resource_group": "rg-northstar-finance",
            "subscription_id": "SYNTHETIC-SUBSCRIPTION-ID",
            "tenant_id": "SYNTHETIC-TENANT-ID",
            "client_secret": "FAKE-SECRET",
            "unexpected_property": "FAKE-SENSITIVE-DATA",
            "tags": {
                "Project": "Northstar",
                "Environment": "Lab",
                "Classification": "Synthetic",
                "Lifecycle": "Temporary",
                "Department": "Finance",
                "OwnerEmail": "admin@example.com"
            }
        }

    def test_approved_fields_retained(self):
        result = sanitize_resource(self.resource)

        for field in ("name", "type", "location", "resource_group"):
            self.assertEqual(result[field], self.resource[field])

    def test_sensitive_fields_removed(self):
        result = sanitize_resource(self.resource)

        for field in ("subscription_id", "tenant_id", "client_secret"):
            self.assertNotIn(field, result)

    def test_unexpected_field_removed(self):
        result = sanitize_resource(self.resource)

        self.assertNotIn("unexpected_property", result)

    def test_approved_tags_retained(self):
        result = sanitize_resource(self.resource)

        self.assertEqual(len(result["tags"]), 5)
        self.assertEqual(result["tags"]["Department"], "Finance")

    def test_unapproved_tag_removed(self):
        result = sanitize_resource(self.resource)

        self.assertNotIn("OwnerEmail", result["tags"])

    def test_sensitive_tag_value_removed(self):
        self.resource["tags"]["Department"] = "FAKE-SECRET"

        result = sanitize_resource(self.resource)

        self.assertNotIn("Department", result["tags"])

    def test_invalid_required_field_rejected(self):
        self.resource["name"] = "Invalid Resource!"

        with self.assertRaises(ValueError):
            sanitize_resource(self.resource)

    def test_missing_required_field_rejected(self):
        del self.resource["name"]

        with self.assertRaises(ValueError):
            sanitize_resource(self.resource)

    def test_original_record_preserved(self):
        sanitize_resource(self.resource)

        self.assertIn("client_secret", self.resource)
        self.assertIn("OwnerEmail", self.resource["tags"])


if __name__ == "__main__":
    unittest.main(
        verbosity=2,
        testRunner=unittest.TextTestRunner(stream=sys.stdout)
)