from sqlalchemy import create_engine ,text 

engine = create_engine(
    "mysql+pymysql://root:root@localhost:3305/python_ai1",
    isolation_level="AUTOCOMMIT"
)

# with engine.connect() as conn:
#     conn.execute(text("""
#         CREATE TABLE students (
#             id INT AUTO_INCREMENT PRIMARY KEY,
#             name VARCHAR(100) NOT NULL,
#             age INT,
#             email VARCHAR(100) UNIQUE
#         )
#     """))
#     conn.commit()

print("Table created successfully!")
with engine.connect() as conn:
    result = conn.execute(text("SHOW TABLES"))

    for table in result:
        print(table[0])