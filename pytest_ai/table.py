import mysql.connector 
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3305,
    database="python_ai"
)

cursor=conn.cursor() 
query = """
CREATE TABLE employee (
    id INT,
    name VARCHAR(100),
    branch VARCHAR(100),
    place VARCHAR(100),
    phone BIGINT
)
"""

cursor.execute("create table emp(id int,name text)")
print("created...")
cursor.close()
conn.close()