from sqlalchemy import Column, Integer, String
from .database import Base  # relative import since inside database folder

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)   # name cannot be null
    email = Column(String(50), unique=True, index=True, nullable=False)  # email cannot be null
