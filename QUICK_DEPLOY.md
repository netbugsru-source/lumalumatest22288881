# Быстрый деплой на Render.com

## Шаг 1: Подготовка

1. Убедитесь, что ваш код загружен в Git репозиторий (GitHub, GitLab, Bitbucket)
2. Получите токен бота от @BotFather в Telegram

## Шаг 2: Деплой через Blueprint (рекомендуется)

1. Войдите в [Render Dashboard](https://dashboard.render.com)
2. Нажмите "New +" → "Blueprint"
3. Подключите ваш Git репозиторий
4. Render автоматически обнаружит `render.yaml` и создаст оба сервиса
5. В настройках Bot Service добавьте переменную:
   - `BOT_TOKEN` = ваш токен от @BotFather
6. Дождитесь завершения деплоя (5-10 минут)

## Шаг 3: Настройка Telegram Bot

1. После деплоя скопируйте URL вашего Mini App (Static Site)
2. Откройте @BotFather в Telegram
3. Выполните команду `/setmenubutton`
4. Выберите вашего бота
5. Введите URL Mini App (например: `https://proizvodstvo-miniapp.onrender.com`)

## Шаг 4: Проверка

1. Откройте бота в Telegram
2. Отправьте `/start`
3. Нажмите кнопку "Открыть приложение"
4. Mini App должен открыться и работать

## Важно!

- На Free Plan сервисы "засыпают" после 15 минут неактивности
- Первый запрос после "сна" может занять 30-60 секунд
- Для production рекомендуется Paid Plan

## Troubleshooting

**Бот не отвечает:**
- Проверьте логи в Render Dashboard
- Убедитесь, что `BOT_TOKEN` установлен правильно

**Mini App не открывается:**
- Проверьте, что URL установлен в @BotFather
- Убедитесь, что `VITE_API_URL` установлен в Mini App

**API не работает:**
- Проверьте CORS настройки
- Убедитесь, что оба сервиса запущены

