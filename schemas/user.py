from pydantic import BaseModel,Field,EmailStr,field_validator
from typing import List,Optional,Literal

AllowedRoles = Literal["admin","user"]

class UserValidation(BaseModel):
    id:Optional[int] = Field(default=None, description="id de l'utilisateur")
    email:str = Field(description="EmailStr")
    username:str = Field(description="nom", min_length=3)
    password:str = Field(description="Mot de passe")
    matricule:int = Field(description="matricule",ge=6)
    contact:int = Field(description="contact",ge=10)
    ip:int = Field(description="ip",ge=4)
    role:AllowedRoles  = Field(description="role")

    @field_validator("role", mode="before")
    @classmethod
    def lower_case_role(cls, val:str) -> str:
        return val.lower()
    model_config = {
        "json_schema_extra": {
            "example":{
                    "email": "Logan",
                    "username": "Striker",
                    "password": "super_mot_de_passe",
                    "matricule": 514126,
                    "contact": 343354500,
                    "ip": 99,
                    "role": "user"
                    
            }
        }
    }