from pydantic_settings import BaseSettings
from pydantic import Field
class Settings(BaseSettings):
    sqlalchemy_database_uri:str = Field(env="SQLALCHEMY_DATABASE_URI")
    jwt_secret_key:str = Field(env="JWT_SECRET_KEY")
    jwt_algo:str = Field(env="JWT_ALGO")
    class Config:
        env_file = ".env"

settings = Settings()