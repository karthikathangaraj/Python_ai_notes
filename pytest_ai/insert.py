import mysql.connector 
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3305,
    database="python_ai"
)

cursor=conn.cursor()  
id = int(input("Enter ID: "))
name = input("Enter Name: ")

q1="INSERT INTO emp(id,name) VALUES(%s, %s) "
values=(id,name)
cursor.execute(q1,values)
conn.commit()
print("done...")
cursor.close()
conn.close()