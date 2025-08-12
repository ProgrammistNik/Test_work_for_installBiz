from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    """
    Модель пользователя для хранения информации об учетных записях.
    """
    __tablename__ = "users"

    # Уникальный идентификатор пользователя
    id = Column(Integer, primary_key=True, index=True)
    
    # Email пользователя (должен быть уникальным)
    email = Column(String, unique=True, index=True, nullable=False)
    
    # Имя пользователя (должно быть уникальным)
    username = Column(String, unique=True, index=True, nullable=False)
    
    # Хешированный пароль пользователя
    hashed_password = Column(String, nullable=False)
    
    # Статус активности пользователя
    is_active = Column(Boolean, default=True)
    
    # Дата и время создания учетной записи
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Дата и время последнего обновления учетной записи
    updated_at = Column(DateTime(timezone=True), onupdate=func.now()) 