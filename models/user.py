from sqlalchemy import Column,Integer,Boolean,String
from db.database import Base
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, autoincrement=True, primary_key=True,index=True)
    email = Column(String,unique=True)
    username = Column(String,unique=True)
    matricule = Column(Integer)
    contact = Column(Integer)
    ip = Column(Integer)
    role = Column(String)
    hashed_password = Column(String)
    status = Column(Boolean, default=True)