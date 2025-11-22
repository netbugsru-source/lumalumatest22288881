# Быстрый старт

## Локальный запуск

1. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Создайте файл `.env`** (см. `ENV_SETUP.md`):
   ```env
   BOT_TOKEN=your_bot_token_here
   MINI_APP_URL=http://localhost:8000/miniapp/index.html
   ```

3. **Запустите бота:**
   ```bash
   python bot/main.py
   ```

4. **Для тестирования Mini App локально:**
   - Запустите локальный сервер в папке `miniapp`:
     ```bash
     cd miniapp
     python -m http.server 8000
     ```
   - Используйте ngrok для создания публичного URL:
     ```bash
     ngrok http 8000
     ```
   - Обновите `MINI_APP_URL` в `.env` на URL от ngrok

## Деплой на Render.com

### Вариант 1: Использование render.yaml (рекомендуется)

1. Загрузите проект в GitHub/GitLab/Bitbucket
2. В Render.com выберите "New" → "Blueprint"
3. Подключите репозиторий
4. Render автоматически создаст оба сервиса (бот и Mini App)
5. Добавьте `BOT_TOKEN` в переменные окружения Web Service
6. Обновите `MINI_APP_URL` после деплоя Static Site

### Вариант 2: Ручное создание

1. **Создайте Web Service для бота:**
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python bot/main.py`
   - Добавьте переменные окружения (см. `ENV_SETUP.md`)

2. **Создайте Static Site для Mini App:**
   - Publish Directory: `miniapp`
   - Build Command: (оставьте пустым)

3. **Обновите `MINI_APP_URL`** в настройках Web Service на URL Static Site

## Проверка работы

1. Найдите вашего бота в Telegram
2. Отправьте команду `/start`
3. Нажмите на кнопку "📱 Открыть Mini App"
4. Проверьте отображение информации в двух вкладках

## Устранение проблем

- **Бот не отвечает**: Проверьте токен и логи в Render Dashboard
- **Mini App не открывается**: Убедитесь, что `MINI_APP_URL` указан правильно и доступен
- **База данных не создается**: Проверьте права на запись в директории

