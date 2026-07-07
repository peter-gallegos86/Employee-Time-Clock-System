import sqlite3
from datetime import datetime

conn = sqlite3.connect('payroll.db')
cursor = conn.cursor()

employee_id = input("Enter Employee ID: ")

clock_out_time = datetime.now()

cursor.execute("""UPDATE TimeEntries SET clock_out = ? WHERE employee_id = ? AND clock_out IS NULL""", (clock_out_time, employee_id))

conn.commit()
conn.close()

print("Clock-out time recorded successfully for Employee ID:", employee_id)