import sqlite3

# Connect to the database you created
conn = sqlite3.connect("github_data.db")
cursor = conn.cursor()

# Write your SQL query here
query = "SELECT name, stars " \
"FROM repos" \
" WHERE language IS NOT NULL" \
" ORDER BY stars DESC"

print("--- Python and JavaScript Projects ---")
cursor.execute(query)
for row in cursor.fetchall():
    print(f"Project: {row[0]} | Stars: {row[1]}")

conn.close()