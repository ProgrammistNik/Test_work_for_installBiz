from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    """
    Базовая схема пользователя с общими полями.
    """
    email: EmailStr
    username: str

class UserCreate(UserBase):
    """
    Схема для создания нового пользователя.
    """
    password: str

class UserLogin(BaseModel):
    """
    Схема для входа пользователя в систему.
    """
    username: str
    password: str

class User(UserBase):
    """
    Схема пользователя для ответов API.
    """
    id: int
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        # Включаем ORM режим для работы с SQLAlchemy
        from_attributes = True

class Token(BaseModel):
    """
    Схема для JWT токена доступа.
    """
    access_token: str
    token_type: str

class TokenData(BaseModel):
    """
    Схема для данных, содержащихся в JWT токене.
    """
    username: Optional[str] = None 