from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
engine = create_engine(
    "mysql+pymysql://root:root@localhost:3305/python_ai1"
)
Base = declarative_base() 
class Emp(Base):
    __tablename__ = "emp1"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    phone = Column(Integer)
Base.metadata.create_all(engine)    
Session = sessionmaker(bind=engine)
session = Session()
employees = session.query(Emp).all()

print("ID\tNAME\t\tPHONE")
print("-" * 35)

for emp in employees:
    print(emp.id, "\t", emp.name, "\t", emp.phone)

# -------------------------
# Close Session
# -------------------------
session.close()
