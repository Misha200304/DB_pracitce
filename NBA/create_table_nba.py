import sqlite3

conn = sqlite3.connect("nba.db")
cursor = conn.cursor()

create_table_query = """
CREATE TABLE IF NOT EXISTS nba(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    team_name TEXT,
    city TEXT,
    conference TEXT,
    championships_won INTEGER
);
"""

cursor.execute(create_table_query)
conn.commit()
conn.close()