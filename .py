import psycopg2
import time

# Wait a bit for Postgres to start
time.sleep(5)

try:
    conn = psycopg2.connect(
        host="my-postgres",
        database="mydb",
        user="user",
        password="pass"
    )
    cur = conn.cursor()

    # 1. Create table if it doesn’t exist
    cur.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name TEXT);")

    # 2. Insert a row
    cur.execute("INSERT INTO users (name) VALUES ('Alice') RETURNING id;")
    conn.commit()

    # 3. Select rows
    cur.execute("SELECT * FROM users;")
    rows = cur.fetchall()

    # 4. Print result
    for row in rows:
        print(row)

    cur.close()
    conn.close()
except Exception as e:
    print("Database operation failed:", e)

