import os
import sqlite3

DB_NAME = "student_detials.db"

# Remove existing DB file if it exists
if os.path.exists(DB_NAME):
    os.remove(DB_NAME)
    print(f"Removed existing {DB_NAME}")

# Create fresh DB and correct table schema
conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS Student_Info (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    gender TEXT,
    contact TEXT,
    dob TEXT,
    address TEXT
)
""")

conn.commit()
conn.close()
print(f"Created new {DB_NAME} with Student_Info table")
