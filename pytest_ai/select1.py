import mysql.connector 
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3305,
    database="python_ai"
)

cursor=conn.cursor() 
q1="select * from emp order by name desc"
cursor.execute(q1)
print(cursor.column_names)
r1=cursor.fetchmany(2)

print(r1)
# for i in r1:
#     print(i)

# cursor.close()
conn.close()    
