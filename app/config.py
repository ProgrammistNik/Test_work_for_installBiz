from pydantic_settings import BaseSettings
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    # URL для подключения к базе данных (по умолчанию SQLite для локальной разработки)
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./auth.db")
    
    # Секретный ключ для подписи JWT токенов
    secret_key: str = os.getenv("SECRET_KEY", "your-secret-key-here")
    
    # Алгоритм шифрования для JWT
    algorithm: str = os.getenv("ALGORITHM", "HS256")
    
    # Время жизни токена доступа в минутах
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    # Хост для запуска приложения
    host: str = os.getenv("HOST", "0.0.0.0")
    
    # Порт для запуска приложения
    port: int = int(os.getenv("PORT", "8000"))
    
    # Режим отладки
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"

settings = Settings() 