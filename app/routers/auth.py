from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from .. import crud, models, schemas, auth
from ..database import get_db
from ..config import settings

# Создаем маршрутизатор для аутентификации
router = APIRouter(prefix="/auth", tags=["authentication"])
    
@router.post("/register", response_model=schemas.User)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    Регистрирует нового пользователя в системе.
    
    Args:
        user: Данные для регистрации пользователя
        db: Сессия базы данных
        
    Returns:
        User: Созданный пользователь
        
    Raises:
        HTTPException: Если пользователь с таким email или username уже существует
    """
    # Проверяем, не существует ли уже пользователь с таким email
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(
            status_code=400,
            detail="Пользователь с таким email уже зарегистрирован"
        )
    
    # Проверяем, не существует ли уже пользователь с таким username
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(
            status_code=400,
            detail="Пользователь с таким именем уже существует"
        )
    
    # Создаем нового пользователя
    return crud.create_user(db=db, user=user)

@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """
    Аутентифицирует пользователя и возвращает JWT токен.
    
    Args:
        form_data: Форма с данными для входа (username и password)
        db: Сессия базы данных
        
    Returns:
        Token: JWT токен доступа
        
    Raises:
        HTTPException: Если учетные данные неверны
    """
    # Аутентифицируем пользователя
    user = crud.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Создаем токен доступа
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = auth.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=schemas.User)
def read_users_me(current_user: models.User = Depends(auth.get_current_active_user)):
    """
    Возвращает информацию о текущем аутентифицированном пользователе.
    
    Args:
        current_user: Текущий активный пользователь
        
    Returns:
        User: Информация о текущем пользователе
    """
    return current_user 