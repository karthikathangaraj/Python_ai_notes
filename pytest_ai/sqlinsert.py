from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine(
    "mysql+pymysql://root:root@localhost:3305/python_ai1"
)

Base = declarative_base()

class Emp1(Base):
    __tablename__ = "emp1"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    phone = Column(Integer)

Session = sessionmaker(bind=engine)
session = Session()

emp = Emp1(name="monika", phone=12345678)

session.add(emp)
session.commit()

print("Record inserted successfully.")

session.close()