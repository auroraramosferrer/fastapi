from datetime import datetime
from secrets import token_bytes
from pydantic import BaseModel, ConfigDict, EmailStr
from typing import Optional

from app.database import Base
from app.models import User


class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class Post(PostBase): 
    id: int
    user_id: int
    created_at: datetime
    user: UserOut
    model_config = ConfigDict(from_attributes=True)

class PostOut(BaseModel):
    Post: Post
    votes: int

class PostCreate(PostBase):
    pass

class Token(BaseModel):
     access_token: str
     token_type: str

class TokenData(BaseModel):
     id: Optional[int] = None

class Vote(BaseModel):
    post_id: int
    dir: int
