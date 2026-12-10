import sqlite3


conn = sqlite3.connect("historical_transactions.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS funding_history(
id INTEGER PRIMARY KEY,
funding_side TEXT,
amount DECIMAL,
date TEXT
);
""")

conn.commit()
conn.close()