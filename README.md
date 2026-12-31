# Employee Payroll Management System

A schema and calculation exercise from an advanced DBMS course — not a
payroll product. It models departments, employees, salary records and
bank account details; the original Oracle scripts also cover attendance,
leave, projects and education, and live in
`Employee-Payroll-Management-System/` together with the project report.
There is no login and no payslip generation.

To make the core schema easy to run anywhere, `sql/` contains a cleaned-up
version for SQLite with departments, employees, accounts and salary tables,
a small seed dataset, and queries for net pay per employee, payroll cost
by department, and employees missing bank details. `payroll.py` holds the
same net-pay calculation in Python, with tests checking the two agree.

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
