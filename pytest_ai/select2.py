from tabulate import tabulate
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3305,
    database="python_ai"
)

cursor = conn.cursor()

cursor.execute("SELECT * FROM emp")

rows = cursor.fetchall()

print(tabulate(rows, headers=cursor.column_names, tablefmt="grid"))

cursor.close()
conn.close()