from sqlalchemy import create_engine ,Column, Integer, String,text 
from sqlalchemy.orm import declarative_base ,Session,sessionmaker
engine = create_engine(
    "mysql+pymysql://root:root@localhost:3305/python_ai1",
    isolation_level="AUTOCOMMIT"
)
Base = declarative_base() 

class emp11(Base):
    __tablename__="emp1"
    id=Column(Integer,primary_key=True,autoincrement=True)
    name=Column(String(100),nullable=False)
    phone=Column(Integer) 

Session =sessionmaker(bind=engine)
session=Session()

emp=emp11(name="karthika",phone=12345678)
session.add(emp)
session.commit()


Base.metadata.create_all(engine)
print("table done...") 
session.close   