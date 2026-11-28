"""Tests for scripts/apply_labels.py. No network and no GitHub CLI are needed.

Usage: python3 scripts/test_apply_labels.py
"""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("apply_labels", Path(__file__).with_name("apply_labels.py"))
apply_labels = importlib.util.module_from_spec(spec)
spec.loader.exec_module(apply_labels)

WANTED = {
    "duplicate": {"name": "duplicate", "color": "CCCCCC", "description": "This issue or pull request already exists"},
    "type:bug": {"name": "type:bug", "color": "D73A4A", "description": "Observed incorrect behavior"},
}


def plan(existing):
    return list(apply_labels.differences(WANTED, existing))


class DifferenceTests(unittest.TestCase):
    def test_missing_label_is_created(self):
        method, endpoint, body = plan({})[1]
        self.assertEqual((method, endpoint, body), ("POST", "labels", WANTED["type:bug"]))

    def test_changed_label_is_updated_in_place(self):
        existing = {name: dict(label) for name, label in WANTED.items()}
        existing["type:bug"]["description"] = "old text"
        method, endpoint, body = plan(existing)[0]
        self.assertEqual(method, "PATCH")
        self.assertEqual(endpoint, "labels/type%3Abug")
        self.assertEqual(body, {"new_name": "type:bug", "color": "D73A4A", "description": "Observed incorrect behavior"})

    def test_identical_labels_need_no_change(self):
        self.assertEqual(plan({name: dict(label) for name, label in WANTED.items()}), [])

    def test_color_case_is_not_a_change(self):
        existing = {name: dict(label) for name, label in WANTED.items()}
        existing["type:bug"]["color"] = "d73a4a"
        self.assertEqual(plan(existing), [])

    def test_missing_description_is_treated_as_empty(self):
        existing = {name: dict(label) for name, label in WANTED.items()}
        existing["duplicate"].pop("description")
        self.assertEqual([(method, endpoint) for method, endpoint, _ in plan(existing)], [("PATCH", "labels/duplicate")])

    def test_unrelated_labels_are_never_touched(self):
        existing = {name: dict(label) for name, label in WANTED.items()}
        existing["wontfix"] = {"name": "wontfix", "color": "FFFFFF", "description": ""}
        changes = plan(existing)
        self.assertEqual(changes, [])
        self.assertNotIn("DELETE", [method for method, _, _ in changes])


class PlanTests(unittest.TestCase):
    def test_plan_with_an_update_can_be_printed(self):
        # Regression: planning raised KeyError('name') whenever an update was pending, before anything was written.
        existing = {name: dict(label) for name, label in WANTED.items()}
        existing["duplicate"]["description"] = "GitHub's default text"
        del existing["type:bug"]
        self.assertEqual(apply_labels.describe(plan(existing)), ["PATCH duplicate", "POST  type:bug"])

    def test_plan_with_creates_only_can_be_printed(self):
        self.assertEqual(apply_labels.describe(plan({})), ["POST  duplicate", "POST  type:bug"])

    def test_empty_plan_prints_nothing(self):
        self.assertEqual(apply_labels.describe([]), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
