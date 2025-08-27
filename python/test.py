import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="v4333",
        database="test"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user;")
    for row in cursor.fetchall():
        print(row)
except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()