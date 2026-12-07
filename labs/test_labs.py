import importlib.util
import csv
import io
import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).parent

def load(path):
    spec = importlib.util.spec_from_file_location(path.replace("/", "_"), ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

workflow = load("business-automation/workflow.py")
sales = load("sales-intelligence/report.py")
crm = load("crm-implementation/crm.py")
support = load("technical-support/diagnose.py")

class BusinessTests(unittest.TestCase):
    def test_sample_and_repeat(self):
        with sqlite3.connect(":memory:") as db:
            first = workflow.process(db, workflow.SAMPLE)
            self.assertEqual(len(first["accepted"]), 1)
            self.assertEqual(first["duplicate"], ["A1"])
            self.assertEqual(len(first["rejected"]), 1)
            self.assertEqual(workflow.process(db, workflow.SAMPLE)["accepted"], [])
    def test_collision(self):
        with sqlite3.connect(":memory:") as db:
            workflow.process(db, workflow.SAMPLE)
            self.assertEqual(workflow.process(db, [{"id":"A1","email":"other@example.com","category":"sales"}])["rejected"][0]["reason"], "id collision")
    def test_malformed(self):
        with sqlite3.connect(":memory:") as db:
            self.assertEqual(len(workflow.process(db,[None, {}, "bad"])["rejected"]),3)

class SalesTests(unittest.TestCase):
    def test_sample_totals(self):
        with open(ROOT/"sales-intelligence/sample.csv", newline="", encoding="utf-8") as source:
            result = sales.report(csv.DictReader(source))
        self.assertEqual(result["accepted_rows"],3)
        self.assertEqual(result["rejected_csv_lines"],[5,6])
        self.assertEqual(result["stores"][1],{"store":"San Miguel","units":3,"revenue":"280.00","gross_profit":"120.00","margin_pct":"42.86"})
    def test_bad_money_and_zero_revenue(self):
        rows = csv.DictReader(io.StringIO("sale_id,store,units,price,unit_cost\na,x,1,NaN,0\nb,x,1,0,0\n"))
        result = sales.report(rows)
        self.assertEqual(result["rejected_csv_lines"],[2])
        self.assertIsNone(result["stores"][0]["margin_pct"])

class CRMTests(unittest.TestCase):
    def test_idempotent_routing(self):
        with sqlite3.connect(":memory:") as db:
            self.assertTrue(crm.intake(db,"demo@example.com","Demo","web")["created"])
            second = crm.intake(db,"DEMO@example.com","Demo","referral")
            self.assertFalse(second["created"])
            self.assertEqual(second["owner"],"inbound")
    def test_stage_rules(self):
        with sqlite3.connect(":memory:") as db:
            crm.intake(db,"demo@example.com","Demo","web")
            with self.assertRaises(ValueError):
                crm.advance(db,"demo@example.com","closed_won")
            for stage in ("qualified","proposal","closed_won"):
                self.assertEqual(crm.advance(db,"demo@example.com",stage),stage)
            with self.assertRaises(ValueError):
                crm.advance(db,"demo@example.com","new")

class SupportTests(unittest.TestCase):
    def test_http_503(self):
        self.assertEqual(support.diagnose(503,"60")["retry_after"],"60")
    def test_permissions_and_routing(self):
        self.assertEqual(support.diagnose(403)["category"],"access")
        self.assertEqual(support.diagnose(404)["category"],"routing")
    def test_invalid(self):
        for value in (True,0,600,"503"):
            with self.assertRaises(ValueError):
                support.diagnose(value)

if __name__ == "__main__":
    unittest.main()
