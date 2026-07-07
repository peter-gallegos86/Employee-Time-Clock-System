import sqlite3

conn = sqlite3.connect('payroll.db')
cursor = conn.cursor()

name = input("Enter Employee name: ")
rate = float(input("Hourly Rate: "))

cursor.execute("INSERT INTO employees (name, hourly_rate) VALUES (?, ?)", (name, rate))

conn.commit()
conn.close()

print("Employee added successfully.")