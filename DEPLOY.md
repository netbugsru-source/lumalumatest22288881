# Инструкция по деплою на Render.com

## Подготовка

1. Убедитесь, что у вас есть:
   - Аккаунт на [Render.com](https://render.com)
   - Telegram Bot Token от @BotFather
   - Git репозиторий с вашим кодом

## Деплой через Render Dashboard

### 1. Деплой Telegram Bot

1. Войдите в Render Dashboard
2. Нажмите "New +" → "Web Service"
3. Подключите ваш Git репозиторий
4. Настройте сервис:
   - **Name**: `proizvodstvo-bot`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot/main.py`
   - **Plan**: Free

5. Добавьте Environment Variables:
   - `BOT_TOKEN` - ваш токен бота от @BotFather
   - `WEBHOOK_HOST` - будет автоматически установлен Render (или используйте `https://your-service.onrender.com`)
   - `MINIAPP_URL` - URL вашего Mini App (будет доступен после деплоя Mini App)
   - `PYTHON_VERSION` - `3.11.0`

6. Нажмите "Create Web Service"

### 2. Деплой Mini App

1. В Render Dashboard нажмите "New +" → "Static Site"
2. Подключите тот же Git репозиторий
3. Настройте:
   - **Name**: `proizvodstvo-miniapp`
   - **Build Command**: `cd miniapp && npm install && npm run build`
   - **Publish Directory**: `miniapp/dist`
   - **Plan**: Free

4. Добавьте Environment Variables:
   - `VITE_API_URL` - URL вашего бота (например: `https://proizvodstvo-bot.onrender.com`)

5. Нажмите "Create Static Site"

### 3. Обновление переменных окружения

После деплоя обоих сервисов:

1. **В Bot Service** обновите `MINIAPP_URL`:
   - Скопируйте URL вашего Static Site (например: `https://proizvodstvo-miniapp.onrender.com`)
   - Вставьте в переменную `MINIAPP_URL` в настройках Bot Service

2. **В Mini App Service** обновите `VITE_API_URL`:
   - Скопируйте URL вашего Bot Service (например: `https://proizvodstvo-bot.onrender.com`)
   - Вставьте в переменную `VITE_API_URL` в настройках Mini App Service
   - Пересоберите Static Site (Render сделает это автоматически)

## Деплой через render.yaml (автоматический)

1. Убедитесь, что файл `render.yaml` находится в корне репозитория
2. В Render Dashboard нажмите "New +" → "Blueprint"
3. Подключите ваш Git репозиторий
4. Render автоматически обнаружит `render.yaml` и создаст оба сервиса
5. Добавьте переменные окружения:
   - В Bot Service: `BOT_TOKEN`
   - Остальные переменные будут установлены автоматически

## Настройка Telegram Bot

1. Откройте @BotFather в Telegram
2. Выберите вашего бота
3. Выполните команду `/setmenubutton`
4. Выберите вашего бота
5. Введите URL вашего Mini App: `https://your-miniapp.onrender.com`
6. Готово!

## Проверка работы

1. Откройте бота в Telegram
2. Отправьте команду `/start`
3. Нажмите кнопку "Открыть приложение"
4. Mini App должен открыться и работать

## Важные замечания

### Free Plan ограничения

- Сервисы "засыпают" после 15 минут неактивности
- Первый запрос после "сна" может занять 30-60 секунд
- Для production рекомендуется использовать Paid Plan

### База данных

- SQLite файл хранится в файловой системе
- На Free Plan данные могут быть потеряны при перезапуске
- Для production рекомендуется использовать PostgreSQL (Render предоставляет бесплатный PostgreSQL)

### Webhook

- Render автоматически устанавливает webhook при деплое
- Убедитесь, что `WEBHOOK_HOST` установлен правильно
- Проверьте логи бота для подтверждения установки webhook

## Обновление

При каждом push в Git репозиторий Render автоматически:
1. Соберет новый билд
2. Перезапустит сервисы
3. Применит изменения

## Troubleshooting

### Бот не отвечает

1. Проверьте логи в Render Dashboard
2. Убедитесь, что `BOT_TOKEN` установлен правильно
3. Проверьте, что webhook установлен (в логах должно быть "Webhook установлен")

### Mini App не открывается

1. Проверьте, что `MINIAPP_URL` в боте совпадает с URL Static Site
2. Убедитесь, что `VITE_API_URL` установлен в Mini App
3. Проверьте консоль браузера на ошибки

### API не работает

1. Проверьте CORS настройки
2. Убедитесь, что `X-Chat-Id` передается в заголовках
3. Проверьте логи API в Render Dashboard

## Миграция на PostgreSQL (опционально)

Для production рекомендуется использовать PostgreSQL:

1. Создайте PostgreSQL Database в Render
2. Обновите `bot/database.py` для использования PostgreSQL
3. Установите `asyncpg` вместо `aiosqlite`
4. Обновите connection string в переменных окружения

