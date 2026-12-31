import sqlite3
import unittest
from pathlib import Path

from payroll import net_pay

ROOT = Path(__file__).resolve().parent.parent


class NetPayTests(unittest.TestCase):
    def test_net_pay_subtracts_both_taxes(self):
        self.assertEqual(net_pay(85000, 2000, 6500), 76500)

    def test_zero_tax_returns_gross(self):
        self.assertEqual(net_pay(50000, 0, 0), 50000)

    def test_negative_input_is_rejected(self):
        with self.assertRaises(ValueError):
            net_pay(-1, 0, 0)

    def test_tax_above_gross_is_rejected(self):
        with self.assertRaises(ValueError):
            net_pay(1000, 700, 400)


class SchemaTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript((ROOT / "sql" / "schema.sql").read_text())
        self.db.executescript((ROOT / "sql" / "seed.sql").read_text())

    def test_net_pay_query_matches_calculation(self):
        rows = self.db.execute(
            "SELECT gross_salary, state_tax, federal_tax,"
            " gross_salary - state_tax - federal_tax FROM salary"
        ).fetchall()
        self.assertEqual(len(rows), 4)
        for gross, state, federal, net in rows:
            self.assertEqual(net, net_pay(gross, state, federal))

    def test_employee_without_bank_details_is_found(self):
        rows = self.db.execute(
            "SELECT e.employee_id FROM employee e"
            " LEFT JOIN account_details a ON a.employee_id = e.employee_id"
            " WHERE a.account_id IS NULL"
        ).fetchall()
        self.assertEqual(rows, [(104,)])

    def test_salary_rejects_tax_above_gross(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute(
                "INSERT INTO salary VALUES (99, 101, 1000, 10, 700, 400, NULL)"
            )


if __name__ == "__main__":
    unittest.main()
