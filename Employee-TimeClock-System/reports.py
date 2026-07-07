import sqlite3

conn = sqlite3.connect('payroll.db')
cursor = conn.cursor()

print("\nEmployee List\n")

cursor.execute("""
SELECT employee_id, name, hourly_rate
FROM Employees
""")

employees = cursor.fetchall()

for employee in employees:
    print(employee)

print("\nTotal Time Entries\n")

cursor.execute("""
SELECT COUNT(*)
FROM TimeEntries
""")

total = cursor.fetchone()

print("Total Entries:", total[0])

print("\nEmployees Clocked In\n")

cursor.execute(""" 
SELECT Employees.name
FROM Employees
JOIN TimeEntries
ON Employees.employee_id = TimeEntries.employee_id
WHERE TimeEntries.clock_out IS NULL
""")

clocked_in = cursor.fetchall()

for person in clocked_in:
    print(person[0])

conn.close()