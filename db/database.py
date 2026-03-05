from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,Session
from sqlalchemy.ext.declarative import declarative_base
from core.config import settings
from typing import Annotated

#engine est le point d'entrée unique de SQLAlchemy. C'est lui qui détient le pool de connexions (le câble physique) vers PostgreSQL.
engine = create_engine(settings.sqlalchemy_database_uri)
#C'est une usine. À chaque fois qu'un utilisateur appelle ton API, on va utiliser SessionLocal() pour créer une "Session" unique pour cet utilisateur.
sessionLocal = sessionmaker(autoflush=False, autocommit= False, bind = engine)
#. Toutes tes classes qui représentent des tables dans la base de données (ex: class HeroDB(Base): ...) devront hériter de cette Base. Cela permet à SQLAlchemy de les recenser.
Base = declarative_base()

#connection à la base
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependancy = Annotated[Session, Depends(get_db)]