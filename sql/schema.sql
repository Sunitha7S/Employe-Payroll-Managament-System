-- Core payroll tables, cleaned up from the original Oracle scripts so the
-- schema runs on SQLite without a database server.
PRAGMA foreign_keys = ON;

CREATE TABLE department (
    department_id   INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL UNIQUE
);

CREATE TABLE employee (
    employee_id   INTEGER PRIMARY KEY,
    first_name    TEXT NOT NULL,
    last_name     TEXT NOT NULL,
    hire_date     TEXT NOT NULL,
    city          TEXT,
    state         TEXT,
    department_id INTEGER REFERENCES department (department_id)
);

CREATE TABLE account_details (
    account_id     INTEGER PRIMARY KEY,
    bank_name      TEXT NOT NULL,
    account_number TEXT NOT NULL,
    employee_id    INTEGER NOT NULL UNIQUE REFERENCES employee (employee_id)
);

CREATE TABLE salary (
    salary_id    INTEGER PRIMARY KEY,
    employee_id  INTEGER NOT NULL REFERENCES employee (employee_id),
    gross_salary REAL NOT NULL CHECK (gross_salary >= 0),
    hourly_pay   REAL CHECK (hourly_pay >= 0),
    state_tax    REAL NOT NULL DEFAULT 0 CHECK (state_tax >= 0),
    federal_tax  REAL NOT NULL DEFAULT 0 CHECK (federal_tax >= 0),
    account_id   INTEGER REFERENCES account_details (account_id),
    CHECK (state_tax + federal_tax <= gross_salary)
);
