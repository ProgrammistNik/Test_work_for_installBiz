from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
import os
import sys

# Добавляем родительскую директорию в путь Python
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.database import Base
from app.models import User  # Импортируем модель для автогенерации
from app.config import settings

# Этот объект представляет собой MetaData для Alembic
target_metadata = Base.metadata

# Другие значения из config, определенные пользователем, могут быть добавлены здесь
# Например, можно добавить: my_important_option = config.get_main_option("my_important_option")

def get_url():
    """
    Получает URL базы данных из настроек приложения.
    """
    return settings.database_url

def run_migrations_offline() -> None:
    """
    Запускает миграции в 'офлайн' режиме.
    
    Это конфигурирует контекст только с URL базы данных
    и не требует активного соединения с базой данных.
    """
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    """
    Запускает миграции в 'онлайн' режиме.
    
    В этом случае мы создаем Engine и связываем его
    с контекстом миграций.
    """
    configuration = config.get_section(config.config_ini_section)
    configuration["sqlalchemy.url"] = get_url()
    
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online() 