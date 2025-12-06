import sqlite3

# Connect (creates the file if it doesn't exist)
conn = sqlite3.connect("student_detials.db")
cur = conn.cursor()

# Create table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS Student_Info (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    regno TEXT,
    department TEXT,
    year TEXT,
    email TEXT
)
""")

conn.commit()
conn.close()
print("Student_Info table ensured in student_detials.db")
