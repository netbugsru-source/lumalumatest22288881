"""Конфигурация бота"""
import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Token
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# База данных
DATABASE_PATH = "proizvodstvo.db"

# Webhook настройки (для production)
# На Render.com WEBHOOK_HOST будет автоматически установлен
WEBHOOK_HOST = os.getenv("WEBHOOK_HOST", "")
WEBHOOK_PATH = f"/webhook/{BOT_TOKEN}"
WEBHOOK_URL = f"{WEBHOOK_HOST}{WEBHOOK_PATH}" if WEBHOOK_HOST else ""

# Mini App URL
MINIAPP_URL = os.getenv("MINIAPP_URL", "http://localhost:5173")

# Роли пользователей
ROLES = {
    "admin": "Администратор",
    "manager": "Менеджер",
    "master": "Мастер",
    "storekeeper": "Кладовщик"
}

# Единицы измерения материалов
MATERIAL_UNITS = [
    "шт",      # штуки
    "м",       # метры
    "кг",      # килограммы
    "л",       # литры
    "м²",      # квадратные метры
    "м³",      # кубические метры
]

# Типы задач
TASK_TYPES = {
    "production": "Производство товара",
    "service": "Дополнительная услуга"
}

