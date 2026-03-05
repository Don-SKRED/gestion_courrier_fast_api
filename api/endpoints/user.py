from fastapi import APIRouter,Body,Depends,HTTPException
from typing import Annotated
from schemas.user import UserValidation
from models.user import User
from starlette import status
from passlib.context import CryptContext
from db.database import db_dependancy
from core.config import settings
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime,timedelta,timezone
from jose import jwt, JWTError
router = APIRouter(
    tags=["user"],
    prefix="/user"
)

# pour le cryptage du mot de passe
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# methode pour l'authenification avec oauth2
def authentication(username:str, password:str, db:db_dependancy):
    found_user = db.query(User).filter(username == User.username).first()
    if not found_user:
        return False
    if not bcrypt_context.verify(password,found_user.hashed_password):
        return False
    return found_user

def create_token(username:str, user_id:str, expires_delta: timedelta):
    encoded_data = {"sub": username, "id":user_id}
    expiration = datetime.now(timezone.utc) + expires_delta
    encoded_data.update({"exp": expiration.timestamp()})
    return jwt.encode(encoded_data,settings.jwt_secret_key,algorithm = settings.jwt_algo)

@router.get("/", status_code=status.HTTP_200_OK)
async def get_user():
    return "get user"

@router.post("/create", status_code=status.HTTP_201_CREATED)
async def create_user(db:db_dependancy,form_data:UserValidation = Body()):
    new_user = User(
        email=form_data.email,
        username=form_data.username,
        matricule=form_data.matricule,
        contact=form_data.contact,
        ip=form_data.ip,
        role=form_data.role,
        hashed_password=bcrypt_context.hash(form_data.password),
        status=True
    )
    db.add(new_user)
    db.commit()
    

@router.post("/login",status_code=status.HTTP_200_OK)
async def login(form_data:Annotated[OAuth2PasswordRequestForm, Depends()],db:db_dependancy):
    user_entry = authentication(form_data.username, form_data.password,db)
    if not user_entry:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    token = create_token(user_entry.username,user_entry.id,timedelta(minutes=30))
    return {"access_token":token,"token_type":"Bearer"}

