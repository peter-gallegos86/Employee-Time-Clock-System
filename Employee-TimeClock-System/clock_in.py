import sqlite3
from datetime import datetime

conn = sqlite3.connect('payroll.db')
cursor = conn.cursor()

employee_id = input("Enter Employee ID: ")

clock_in_time = datetime.now()

cursor.execute("""INSERT INTO TimeEntries (employee_id, clock_in) VALUES (?, ?)""", (employee_id, clock_in_time))

conn.commit()
conn.close()

print("Clock-in time recorded successfully for Employee ID:", employee_id)