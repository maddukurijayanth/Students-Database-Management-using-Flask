import sqlite3
from pprint import pprint

db = "student_detials.db"
conn = sqlite3.connect(db)
conn.row_factory = sqlite3.Row
cur = conn.cursor()

cur.execute("SELECT * FROM Student_Info")
rows = cur.fetchall()

print(f"Total rows: {len(rows)}\n")
for r in rows:
    # convert sqlite3.Row to dict for pretty printing
    pprint(dict(r))

conn.close()
