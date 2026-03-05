from fastapi import FastAPI
from api.endpoints import user
from db.database import Base,engine
import models

app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(user.router)