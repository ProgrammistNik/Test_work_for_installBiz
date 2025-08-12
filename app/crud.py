from sqlalchemy.orm import Session
from passlib.context import CryptContext
from . import models, schemas

# Контекст для хеширования паролей
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Проверяет соответствие обычного пароля его хешу.
    
    Args:
        plain_password: Обычный пароль
        hashed_password: Хешированный пароль
        
    Returns:
        bool: True если пароли совпадают, False в противном случае
    """
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """
    Создает хеш из обычного пароля.
    
    Args:
        password: Обычный пароль
        
    Returns:
        str: Хешированный пароль
    """
    return pwd_context.hash(password)

def get_user_by_email(db: Session, email: str):
    """
    Получает пользователя по email адресу.
    
    Args:
        db: Сессия базы данных
        email: Email адрес пользователя
        
    Returns:
        User: Объект пользователя или None если не найден
    """
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_username(db: Session, username: str):
    """
    Получает пользователя по имени пользователя.
    
    Args:
        db: Сессия базы данных
        username: Имя пользователя
        
    Returns:
        User: Объект пользователя или None если не найден
    """
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_id(db: Session, user_id: int):
    """
    Получает пользователя по ID.
    
    Args:
        db: Сессия базы данных
        user_id: ID пользователя
        
    Returns:
        User: Объект пользователя или None если не найден
    """
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    """
    Получает список пользователей с пагинацией.
    
    Args:
        db: Сессия базы данных
        skip: Количество записей для пропуска
        limit: Максимальное количество записей для возврата
        
    Returns:
        List[User]: Список пользователей
    """
    return db.query(models.User).offset(skip).limit(limit).all()

def create_user(db: Session, user: schemas.UserCreate):
    """
    Создает нового пользователя в базе данных.
    
    Args:
        db: Сессия базы данных
        user: Данные для создания пользователя
        
    Returns:
        User: Созданный пользователь
    """
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, username: str, password: str):
    """
    Аутентифицирует пользователя по имени и паролю.
    
    Args:
        db: Сессия базы данных
        username: Имя пользователя
        password: Пароль пользователя
        
    Returns:
        User: Объект пользователя если аутентификация успешна, False в противном случае
    """
    user = get_user_by_username(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user 