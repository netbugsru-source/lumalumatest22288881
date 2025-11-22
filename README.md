# Telegram Bot с Mini App

Telegram бот с Mini App, отображающий информацию об аккаунте пользователя в стиле iOS 18.

## Структура проекта

```
.
├── bot/
│   ├── main.py          # Основной файл бота (Aiogram 3.x)
│   └── database.py      # Работа с базой данных SQLite
├── miniapp/
│   ├── index.html       # HTML страница Mini App
│   ├── styles.css       # Стили в стиле iOS 18
│   └── app.js           # JavaScript логика Mini App
├── requirements.txt     # Python зависимости
├── runtime.txt          # Версия Python
├── render.yaml          # Конфигурация для Render.com
└── README.md            # Документация
```

## Локальная разработка

### Требования

- Python 3.11+
- Telegram Bot Token (получить у [@BotFather](https://t.me/BotFather))

### Установка

1. Клонируйте репозиторий или скачайте файлы проекта.

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Создайте файл `.env` в корне проекта:
```
BOT_TOKEN=your_bot_token_here
MINI_APP_URL=http://localhost:8000/miniapp/index.html
```

4. Запустите бота:
```bash
python bot/main.py
```

### Тестирование Mini App локально

Для тестирования Mini App локально вам нужно:

1. Запустить локальный веб-сервер в папке `miniapp`:
```bash
cd miniapp
python -m http.server 8000
```

2. Использовать ngrok или аналогичный инструмент для создания публичного URL:
```bash
ngrok http 8000
```

3. Обновить `MINI_APP_URL` в `.env` на URL от ngrok.

## Обновление проекта на GitHub

Для обновления проекта на GitHub используйте скрипт `update_github.bat`:

1. **Дважды кликните на `update_github.bat`**
2. Скрипт автоматически:
   - Проверит наличие Git
   - Инициализирует репозиторий (если нужно)
   - Добавит все изменения
   - Создаст коммит (можно ввести свое сообщение)
   - Загрузит на GitHub

**Или вручную через командную строку:**
```bash
git add .
git commit -m "Ваше сообщение"
git push origin main
```

## Деплой на Render.com

📖 **Подробная пошаговая инструкция**: См. [`DEPLOY_RENDER.md`](DEPLOY_RENDER.md)

### Шаг 1: Подготовка репозитория

1. Создайте репозиторий на GitHub/GitLab/Bitbucket.
2. Загрузите все файлы проекта в репозиторий.

### Шаг 2: Создание Web Service для бота

1. Войдите в [Render.com](https://render.com) и создайте новый **Web Service**.
2. Подключите ваш репозиторий.
3. Настройки:
   - **Name**: `telegram-bot`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot/main.py`
   - **Plan**: Free или выше

4. Добавьте переменные окружения:
   - `BOT_TOKEN` - токен вашего бота от BotFather (обязательно!)
   - `RENDER_EXTERNAL_URL` - будет автоматически установлен Render (не нужно добавлять вручную, если используете render.yaml)
   - `MINI_APP_URL` - URL вашего Static Site (обновите после создания Static Site, например: `https://miniapp.onrender.com/index.html`)
   - `PORT` - `8000` (Render установит автоматически)
   - `DB_PATH` - `user.db` (опционально)

### Шаг 3: Создание Static Site для Mini App

1. В Render.com создайте новый **Static Site**.
2. Настройки:
   - **Name**: `miniapp`
   - **Build Command**: (оставьте пустым или `echo "No build needed"`)
   - **Publish Directory**: `miniapp`

3. После деплоя скопируйте URL вашего Static Site (например, `https://miniapp.onrender.com`).

### Шаг 4: Обновление переменных окружения

1. Вернитесь в настройки Web Service для бота.
2. Обновите переменную `MINI_APP_URL` на полный URL вашего Static Site с путем к index.html (например, `https://miniapp.onrender.com/index.html`).
3. Убедитесь, что `RENDER_EXTERNAL_URL` установлен автоматически (Render делает это сам).

**Альтернатива**: Если вы используете `render.yaml`, вы можете обновить URL в файле `render.yaml` и перезадеплоить.

### Шаг 5: Деплой

1. Render автоматически задеплоит оба сервиса.
2. Дождитесь завершения деплоя.
3. Проверьте логи бота на наличие ошибок.

## Использование

1. Найдите вашего бота в Telegram.
2. Отправьте команду `/start`.
3. Нажмите на кнопку "📱 Открыть Mini App".
4. В Mini App вы увидите две вкладки:
   - **Общее**: Аватар, имя, фамилия, username
   - **Подробно**: User ID, Telegram Premium, язык, платформа, версия приложения

## Особенности

- ✅ База данных SQLite для хранения ID пользователей
- ✅ Автоматическая запись пользователей при команде /start
- ✅ Современный дизайн в стиле iOS 18
- ✅ Адаптивный интерфейс
- ✅ Поддержка Telegram Premium
- ✅ Определение платформы (iOS/Android/Web)
- ✅ Готовность к деплою на Render.com

## Технологии

- **Backend**: Python 3.11, Aiogram 3.10, aiosqlite, aiohttp
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: SQLite
- **Deployment**: Render.com

## Переменные окружения

| Переменная | Описание | Обязательная |
|------------|----------|--------------|
| `BOT_TOKEN` | Токен Telegram бота | Да |
| `RENDER_EXTERNAL_URL` | URL для вебхука (автоматически на Render) | Нет (автоматически) |
| `WEBHOOK_URL` | Альтернативный URL для вебхука | Нет |
| `MINI_APP_URL` | URL Mini App (Static Site) с путем к index.html | Да |
| `PORT` | Порт для веб-сервера | Нет (по умолчанию 8000) |
| `DB_PATH` | Путь к файлу базы данных | Нет (по умолчанию user.db) |
| `WEBHOOK_SECRET` | Секретный токен для вебхука | Нет |

## Поддержка

При возникновении проблем проверьте:
1. Логи в Render Dashboard
2. Правильность переменных окружения
3. Доступность Mini App URL
4. Корректность токена бота

## Лицензия

MIT License

