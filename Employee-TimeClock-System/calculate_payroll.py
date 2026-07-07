import sqlite3
from datetime import datetime

conn = sqlite3.connect('payroll.db')
cursor = conn.cursor()

cursor.execute("""
SELECT
    Employees.name,
    Employees.hourly_rate,
    TimeEntries.clock_in,
    TimeEntries.clock_out
FROM Employees
JOIN TimeEntries
ON Employees.employee_id = TimeEntries.employee_id
WHERE TimeEntries.clock_out IS NOT NULL""")

records = cursor.fetchall()

print("\nPayroll Report\n")

for record in records:

    name = record[0]
    rate = record[1]

    clock_in = datetime.fromisoformat(record[2])
    clock_out = datetime.fromisoformat(record[3])

    hours = (clock_out - clock_in).total_seconds() / 3600

    pay = hours * rate

    print("-------------------------------")
    print("Employee Name:", name)
    print("Hours worked:", round(hours, 2))
    print("Hourly Rate: $", rate)
    print("Pay: $", round(pay, 2))
