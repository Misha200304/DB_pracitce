import sqlite3

conn = sqlite3.connect("nba.db")
cursor = conn.cursor()

fetch_query = """
SELECT *
FROM nba;
"""

cursor.execute(fetch_query)
nba_results = cursor.fetchall()
conn.close()

print(nba_results)