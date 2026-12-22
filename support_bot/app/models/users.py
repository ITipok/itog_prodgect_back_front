from sqlalchemy import Column, Integer, String, Boolean
from pydantic import BaseModel, Field
from app.models import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(64), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_superuser = Column(Boolean, default=False, nullable=False)

class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=64, pattern=r"^\w+$")
    password: str = Field(min_length=8, max_length=64)

class UserOut(BaseModel):
    id: int
    username: str
    is_superuser: bool
    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


