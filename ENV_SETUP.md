# Настройка переменных окружения

## Для локальной разработки

Создайте файл `.env` в корне проекта со следующим содержимым:

```env
BOT_TOKEN=your_bot_token_here
MINI_APP_URL=http://localhost:8000/miniapp/index.html
WEBHOOK_URL=
WEBHOOK_SECRET=my-secret
PORT=8000
DB_PATH=user.db
```

**Важно**: 
- Замените `your_bot_token_here` на реальный токен от [@BotFather](https://t.me/BotFather)
- Для локального тестирования Mini App используйте ngrok или аналогичный сервис для создания публичного URL

## Для деплоя на Render.com

### Web Service (Бот)

В настройках Web Service добавьте следующие переменные окружения:

- `BOT_TOKEN` - ваш токен бота (обязательно!)
- `MINI_APP_URL` - URL вашего Static Site с путем к index.html (например: `https://miniapp.onrender.com/index.html`)
- `RENDER_EXTERNAL_URL` - устанавливается автоматически Render (не нужно добавлять вручную)
- `PORT` - `8000` (опционально, Render установит автоматически)
- `DB_PATH` - `user.db` (опционально)

### Static Site (Mini App)

Для Static Site переменные окружения не требуются.

## Получение токена бота

1. Откройте Telegram и найдите [@BotFather](https://t.me/BotFather)
2. Отправьте команду `/newbot`
3. Следуйте инструкциям для создания бота
4. Скопируйте полученный токен и используйте его в переменной `BOT_TOKEN`

