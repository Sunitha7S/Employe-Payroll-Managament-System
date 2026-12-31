# Employee Payroll Management System

A database project for employee payroll: departments, employees, salary
records, bank account details, attendance and leave. The original scripts
were written for Oracle SQL as part of an advanced DBMS course and live in
`Employee-Payroll-Management-System/` together with the project report.

To make the schema easy to run anywhere, `sql/` contains a cleaned-up
version for SQLite with the same core tables, a small seed dataset, and
queries for monthly net pay and department headcount. `payroll.py` holds
the net-pay calculation used by those queries, with tests.

## Layout

- `Employee-Payroll-Management-System/` — original Oracle scripts
  (`CREATETABLES`, `INSERT`, `UPDATE`, `CONCEPTS`) and the PDF report.
- `sql/schema.sql` — departments, employees, accounts and salary tables
  with primary keys, foreign keys and basic checks.
- `sql/seed.sql` — a few departments and employees to try queries against.
- `sql/queries.sql` — net pay per employee, payroll cost by department,
  and employees missing bank details.
- `payroll.py` — net-pay calculation: gross minus state and federal tax.
- `tests/test_payroll.py` — unit tests for the calculation and the schema.

## Running it

No installation needed beyond Python 3:

```bash
python3 -m unittest discover -s tests
python3 - <<'PY'
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript(open("sql/schema.sql").read())
db.executescript(open("sql/seed.sql").read())
for row in db.execute(open("sql/queries.sql").read().split(";")[0]):
    print(row)
PY
```

## How net pay is worked out

Net pay is gross salary minus state tax and federal tax. Taxes are stored
as amounts for the pay period, not percentages, which matches the original
Oracle schema. The calculation rejects negative values and taxes larger
than the gross amount instead of quietly returning a negative salary.

## Limits

This is a schema and calculation exercise, not a payroll product. There is
no login, no payslip generation, and tax rules are whatever amounts are
entered in the salary table. The Oracle scripts in the nested folder are
course material and are not run by the tests.
