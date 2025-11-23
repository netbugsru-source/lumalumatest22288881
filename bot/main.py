"""Главный файл Telegram бота"""
import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web
from bot.config import BOT_TOKEN, DATABASE_PATH, MINIAPP_URL, WEBHOOK_URL, WEBHOOK_HOST
from bot.database import Database
from bot.api.routes import setup_api_routes

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
db = Database()
notification_service = None  # Будет инициализирован в on_startup


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Обработчик команды /start"""
    chat_id = message.from_user.id
    username = message.from_user.username
    full_name = message.from_user.full_name
    
    # Проверяем или создаем пользователя
    user = await db.get_user_by_chat_id(chat_id)
    if not user:
        # Первый пользователь - админ
        all_users = await db.get_all_users()
        role = "admin" if not all_users else "storekeeper"
        await db.create_user(chat_id, username, full_name, role)
        user = await db.get_user_by_chat_id(chat_id)
    
    role_name = {
        "admin": "Администратор",
        "manager": "Менеджер",
        "master": "Мастер",
        "storekeeper": "Кладовщик"
    }.get(user['role'], "Сотрудник")
    
    # Кнопка для открытия Mini App
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="📱 Открыть приложение",
            web_app=WebAppInfo(url=MINIAPP_URL)
        )]
    ])
    
    await message.answer(
        f"👋 Добро пожаловать, {full_name}!\n\n"
        f"Ваша роль: {role_name}\n\n"
        f"Используйте кнопку ниже для открытия приложения:",
        reply_markup=keyboard
    )


@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    """Обработчик команды /help"""
    help_text = """
📖 Доступные команды:

/start - Начать работу с ботом
/help - Показать эту справку
/app - Открыть приложение

🔔 Бот будет отправлять уведомления о:
• Новых задачах
• Просроченных задачах
• Низких остатках материалов
"""
    await message.answer(help_text)


@dp.message(Command("app"))
async def cmd_app(message: types.Message):
    """Открыть Mini App"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="📱 Открыть приложение",
            web_app=WebAppInfo(url=MINIAPP_URL)
        )]
    ])
    await message.answer("Нажмите кнопку для открытия приложения:", reply_markup=keyboard)


async def on_startup(bot: Bot):
    """Инициализация при запуске"""
    global notification_service
    logger.info("Инициализация базы данных...")
    await db.init_db()
    logger.info("База данных инициализирована")
    
    # Инициализация сервиса уведомлений
    from bot.services.notifications import NotificationService
    notification_service = NotificationService(bot, db)
    # Запускаем фоновую задачу проверки уведомлений
    asyncio.create_task(notification_service.start_daily_checks())
    logger.info("Сервис уведомлений запущен")
    
    # Устанавливаем webhook для production
    if WEBHOOK_HOST:
        await bot.set_webhook(WEBHOOK_URL)
        logger.info(f"Webhook установлен: {WEBHOOK_URL}")
    else:
        logger.info("Webhook не настроен, используется polling")
    
    logger.info("Бот готов к работе")


async def on_shutdown(bot: Bot):
    """Очистка при остановке"""
    if WEBHOOK_HOST:
        await bot.delete_webhook()
    await bot.session.close()


async def main():
    """Главная функция"""
    # Инициализация БД
    await db.init_db()
    
    # Регистрация обработчиков
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    
    # Запуск бота
    if WEBHOOK_HOST:
        # Webhook режим (production)
        app = web.Application()
        webhook_requests_handler = SimpleRequestHandler(
            dispatcher=dp,
            bot=bot,
        )
        webhook_requests_handler.register(app, path=f"/webhook/{BOT_TOKEN}")
        setup_application(app, dp, bot=bot)
        
        # Настройка API маршрутов для Mini App
        setup_api_routes(app)
        
        logger.info("Запуск бота в режиме webhook...")
        return app
    else:
        # Polling режим (development) - создаем отдельный сервер для API
        app = web.Application()
        setup_api_routes(app)
        
        # Запускаем API сервер в фоне
        runner = web.AppRunner(app)
        await runner.setup()
        port = int(os.getenv('PORT', '8000'))
        site = web.TCPSite(runner, '0.0.0.0', port)
        await site.start()
        logger.info(f"API сервер запущен на порту {port}")
        
        logger.info("Запуск бота в режиме polling...")
        await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        if WEBHOOK_HOST:
            # Для production с webhook
            app = asyncio.run(main())
            port = int(os.getenv('PORT', '8000'))
            web.run_app(app, host="0.0.0.0", port=port)
        else:
            # Для development с polling
            asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен")

