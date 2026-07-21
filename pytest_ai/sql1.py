from sqlalchemy import create_engine ,text 

engine = create_engine(
    "mysql+pymysql://root:root@localhost:3305/python_ai1",
    isolation_level="AUTOCOMMIT"
)

# with engine.connect() as con:
#     con.execute(text("create database python_ai1"))
# with engine.connect() as conn:
#     result = conn.execute(text("SHOW DATABASES"))
#     for db in result:
#         print(db[0])    
# print("done db")    

with engine.connect() as conn:
    print("Connected Successfully!")
