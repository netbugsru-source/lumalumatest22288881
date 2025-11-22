import os
import logging
from aiogram import Bot, Dispatcher
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.filters import Command
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web
from database import init_db, add_user

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Получение токена из переменных окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не установлен в переменных окружения")

# Получение URL для вебхука
# На Render.com используем RENDER_EXTERNAL_URL, иначе WEBHOOK_URL
RENDER_EXTERNAL_URL = os.getenv("RENDER_EXTERNAL_URL", "")
WEBHOOK_URL = os.getenv("WEBHOOK_URL", RENDER_EXTERNAL_URL)
WEBHOOK_PATH = "/webhook"
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "my-secret")

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# URL для Mini App
MINI_APP_URL = os.getenv("MINI_APP_URL", "https://your-miniapp.onrender.com/index.html")


@dp.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    user_id = message.from_user.id
    
    # Добавляем пользователя в базу данных (если его там еще нет)
    await add_user(user_id)
    
    # Создаем inline-кнопку с Mini App
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📱 Открыть Mini App",
                    web_app=WebAppInfo(url=MINI_APP_URL)
                )
            ]
        ]
    )
    
    # Отправляем приветственное сообщение
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Добро пожаловать в наш бот! Нажмите на кнопку ниже, чтобы открыть Mini App и посмотреть информацию о вашем аккаунте.",
        reply_markup=keyboard
    )


async def on_startup(bot: Bot) -> None:
    """Инициализация при запуске"""
    # Если установлен WEBHOOK_URL, настраиваем вебхук
    if WEBHOOK_URL:
        webhook_url = f"{WEBHOOK_URL}{WEBHOOK_PATH}"
        await bot.set_webhook(
            url=webhook_url,
            secret_token=WEBHOOK_SECRET
        )
        logger.info(f"Webhook установлен: {webhook_url}")
    else:
        logger.info("Используется polling режим")


async def on_shutdown(bot: Bot) -> None:
    """Очистка при остановке"""
    if WEBHOOK_URL:
        await bot.delete_webhook()
    await bot.session.close()


def main():
    """Главная функция для запуска бота"""
    import asyncio
    
    # Регистрируем обработчики
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    
    # Если установлен WEBHOOK_URL, используем вебхук
    if WEBHOOK_URL:
        # Создаем aiohttp приложение
        app = web.Application()
        
        # Инициализируем БД при старте приложения через startup hook
        async def init_db_on_startup(app):
            await init_db()
            logger.info("База данных инициализирована")
        
        app.on_startup.append(init_db_on_startup)
        
        # Настраиваем обработчик вебхука
        webhook_requests_handler = SimpleRequestHandler(
            dispatcher=dp,
            bot=bot,
            secret_token=WEBHOOK_SECRET,
        )
        webhook_requests_handler.register(app, path=WEBHOOK_PATH)
        
        # Настраиваем приложение
        setup_application(app, dp, bot=bot)
        
        # Запускаем сервер
        port = int(os.getenv("PORT", 8000))
        logger.info(f"Запуск веб-сервера на порту {port}")
        
        # Используем AppRunner для правильного запуска без конфликтов event loop
        runner = web.AppRunner(app, access_log=None)
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        try:
            loop.run_until_complete(runner.setup())
            site = web.TCPSite(runner, "0.0.0.0", port)
            loop.run_until_complete(site.start())
            logger.info(f"Сервер запущен на порту {port}")
            loop.run_forever()
        except (KeyboardInterrupt, SystemExit):
            logger.info("Остановка сервера...")
        finally:
            loop.run_until_complete(runner.cleanup())
            loop.close()
    else:
        # Используем polling
        async def polling_main():
            await init_db()
            await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
        
        asyncio.run(polling_main())


if __name__ == "__main__":
    main()

