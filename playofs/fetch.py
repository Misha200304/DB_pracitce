import sqlite3

# 1. Connect to (or create) the database
conn = sqlite3.connect("playoffs.db")

# 2. Create a cursor object
cur = conn.cursor()

# 3. SQL query to create a table
featch_query = """
    SELECT *
    FROM playoffs;
"""


# 4. Execute the query
cur.execute(featch_query)

# 5. Commit changes and close connection
result = cur.fetchall()
conn.close()

print(result)