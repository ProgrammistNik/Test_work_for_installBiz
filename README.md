# Система авторизации

Проект представляет собой полноценную систему авторизации с REST API на FastAPI и веб-интерфейсом.

## Технологии

- **Backend**: Python 3.12, FastAPI, SQLAlchemy, Alembic
- **База данных**: SQLite (разработка), PostgreSQL (продакшн)
- **Аутентификация**: JWT токены, bcrypt хеширование
- **Frontend**: HTML, CSS, Bootstrap 5 (темная тема)
- **Контейнеризация**: Docker, Docker Compose
- **Валидация**: Pydantic v2, email-validator

## Структура проекта

```
├── app/
│   ├── __init__.py
│   ├── config.py          # Конфигурация приложения
│   ├── database.py        # Настройки БД и сессии
│   ├── models.py          # SQLAlchemy модели
│   ├── schemas.py         # Pydantic схемы
│   ├── crud.py           # CRUD операции
│   ├── auth.py           # Логика аутентификации
│   └── routers/
│       ├── __init__.py
│       └── auth.py        # API эндпоинты
├── static/
│   ├── index.html         # Главная страница
│   └── styles.css         # Стили
├── alembic/               # Миграции БД
├── main.py                # Точка входа
├── requirements.txt       # Зависимости Python
├── Dockerfile            # Образ приложения
├── docker-compose.yml    # Оркестрация сервисов
└── .env.example          # Шаблон переменных окружения
```

## Быстрый старт

### Локальная разработка

1. **Клонирование и настройка**
```bash
git clone <repository-url>
cd Test_work_for_installBiz
```

2. **Создание виртуального окружения**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Установка зависимостей**
```bash
pip install -r requirements.txt
```

4. **Настройка переменных окружения**
```bash
cp .env.example .env
# Необходимо отредактировать под собственные параметры .env файл под ваши нужды
```

5. **Запуск приложения**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Docker

```bash
docker-compose up -d
```

## API Endpoints

### Публичные эндпоинты

| Метод | Путь | Описание |
|-------|------|----------|
| `GET` | `/` | Главная страница |
| `GET` | `/health` | Проверка состояния |
| `POST` | `/auth/register` | Регистрация пользователя |
| `POST` | `/auth/login` | Аутентификация |

### Защищенные эндпоинты

| Метод | Путь | Описание | Аутентификация |
|-------|------|----------|----------------|
| `GET` | `/auth/me` | Профиль пользователя | JWT Bearer |

### Документация API

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Модели данных

### User

```python
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```


### Миграции БД

```bash
# Создание новой миграции
alembic revision --autogenerate -m "Описание изменений"

# Применение миграций
alembic upgrade head

# Откат миграции
alembic downgrade -1
```

## Развертывание

### Продакшн

1. **Настройка переменных окружения**
   - Установите `SECRET_KEY`
   - Настройте `DATABASE_URL` для PostgreSQL
   - Отключите `DEBUG`

2. **База данных**
   - Создайте PostgreSQL базу
   - Примените миграции: `alembic upgrade head`

3. **Запуск**
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

### Docker

```bash
# Сборка образа
docker build -t auth-system .

# Запуск контейнера
docker run -p 8000:8000 auth-system
```
<img width="1851" height="967" alt="Снимок экрана 2025-08-10 160557" src="https://github.com/user-attachments/assets/85109c8e-e3df-425e-b959-f0e3e95bc200" />
<img width="1847" height="973" alt="успешнывй вход" src="https://github.com/user-attachments/assets/78a3a602-e2e6-4626-ac52-d42350148aa8" />
<img width="1845" height="961" alt="форма регистрации" src="https://github.com/user-attachments/assets/460e48de-d10a-4021-b83f-365c39ddd841" />
<img width="1817" height="965" alt="Форма_входа" src="https://github.com/user-attachments/assets/ca8ea8f2-4f6d-48f2-975e-ecc915716789" />
