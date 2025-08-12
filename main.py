from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from app.database import engine
from app import models
from app.routers import auth

# Инициализируем FastAPI приложение
app = FastAPI(
    title="Система авторизации",
    description="API для регистрации и входа пользователей",
    version="1.0.0"
)

@app.on_event("startup")
async def startup_event():
    """
    Событие, выполняемое при запуске приложения.
    Создает таблицы в базе данных.
    """
    try:
        models.Base.metadata.create_all(bind=engine)
        print("✅ Таблицы базы данных созданы успешно")
    except Exception as e:
        print(f"❌ Ошибка при создании таблиц: {e}")

# Подключаем маршрутизатор аутентификации
app.include_router(auth.router)

# Подключаем статические файлы (HTML, CSS)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def root():
    """
    Главная страница приложения.
    Возвращает HTML файл с формой авторизации.
    """
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/health")
async def health_check():
    """
    Проверка состояния приложения.
    Используется для мониторинга и проверки работоспособности.
    """
    return {"status": "healthy", "message": "Приложение работает"} 