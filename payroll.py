"""Net-pay calculation for the payroll schema in sql/schema.sql.

Taxes are amounts for the pay period, matching the salary table, rather
than percentages.
"""


def net_pay(gross_salary, state_tax, federal_tax):
    """Return gross salary minus state and federal tax.

    Raises ValueError for negative inputs or when the combined tax is
    larger than the gross salary, which would mean bad data rather than
    a real payslip.
    """
    values = {
        "gross_salary": gross_salary,
        "state_tax": state_tax,
        "federal_tax": federal_tax,
    }
    for name, value in values.items():
        if value < 0:
            raise ValueError(f"{name} cannot be negative")
    if state_tax + federal_tax > gross_salary:
        raise ValueError("combined tax cannot exceed gross salary")
    return round(gross_salary - state_tax - federal_tax, 2)
