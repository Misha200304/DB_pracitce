import sqlite3

# 1. Connect to (or create) the database
conn = sqlite3.connect("playoffs.db")

# 2. Create a cursor object
cur = conn.cursor()

# 3. SQL query to create a table
insert_query = """
INSERT INTO playoffs (city, name)
VALUES ('San Francisco', '49ERS'),
        ('Seattle', 'SEAHAWKS'),
        ('Los Angeles', 'RAMS'),
        ('Chicago', 'BEARS');
"""


# 4. Execute the query
cur.execute(insert_query)

# 5. Commit changes and close connection
conn.commit()
conn.close()