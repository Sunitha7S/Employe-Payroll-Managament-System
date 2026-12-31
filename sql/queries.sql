-- Net pay per employee for the stored pay period.
SELECT e.employee_id,
       e.first_name || ' ' || e.last_name AS employee,
       s.gross_salary,
       s.gross_salary - s.state_tax - s.federal_tax AS net_pay
FROM salary s
JOIN employee e ON e.employee_id = s.employee_id
ORDER BY net_pay DESC;

-- Total payroll cost by department.
SELECT d.department_name, COUNT(*) AS employees, SUM(s.gross_salary) AS gross_total
FROM salary s
JOIN employee e ON e.employee_id = s.employee_id
JOIN department d ON d.department_id = e.department_id
GROUP BY d.department_name
ORDER BY gross_total DESC;

-- Employees who cannot be paid yet because bank details are missing.
SELECT e.employee_id, e.first_name || ' ' || e.last_name AS employee
FROM employee e
LEFT JOIN account_details a ON a.employee_id = e.employee_id
WHERE a.account_id IS NULL;
