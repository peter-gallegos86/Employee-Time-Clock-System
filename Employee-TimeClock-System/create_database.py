import sqlite3

conn = sqlite3.connect("payroll.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    hourly_rate REAL NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS TimeEntries (
    entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER,
    clock_in TEXT,
    clock_out TEXT,
    FOREIGN KEY(employee_id) REFERENCES Employees(employee_id)
)
""")

conn.commit()
conn.close()

print("Database created")