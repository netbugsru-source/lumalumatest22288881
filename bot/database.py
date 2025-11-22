import aiosqlite
import os
import logging

logger = logging.getLogger(__name__)

# Путь к базе данных
DB_PATH = os.getenv("DB_PATH", "user.db")


async def init_db():
    """Инициализация базы данных и создание таблицы"""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY
                )
            """)
            await db.commit()
            logger.info("База данных инициализирована успешно")
    except Exception as e:
        logger.error(f"Ошибка при инициализации базы данных: {e}")
        raise


async def add_user(user_id: int):
    """Добавление пользователя в базу данных (только если его там еще нет)"""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            # Проверяем, существует ли пользователь
            cursor = await db.execute(
                "SELECT user_id FROM users WHERE user_id = ?",
                (user_id,)
            )
            existing_user = await cursor.fetchone()
            
            # Если пользователя нет, добавляем его
            if not existing_user:
                await db.execute(
                    "INSERT INTO users (user_id) VALUES (?)",
                    (user_id,)
                )
                await db.commit()
                logger.info(f"Пользователь {user_id} добавлен в базу данных")
            else:
                logger.info(f"Пользователь {user_id} уже существует в базе данных")
    except Exception as e:
        logger.error(f"Ошибка при добавлении пользователя {user_id}: {e}")
        raise

