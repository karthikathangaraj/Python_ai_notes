import mysql.connector 
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3305
)

cursor=conn.cursor()
cursor.execute("create database python_ai")
print("done...")
cursor.close()
conn.close()