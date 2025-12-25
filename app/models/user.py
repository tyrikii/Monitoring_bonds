from beanie import Document
from pydantic import EmailStr, BaseModel, Field

class User(Document):
    email: EmailStr
    hashed_password: str

    class Settings:
        name = "users"

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)
