# 🚀 Быстрый деплой на Render

## Ваш токен бота

Получите токен у [@BotFather](https://t.me/BotFather) и добавьте его в переменные окружения на Render.

---

## 📋 Чек-лист деплоя

### 1️⃣ Static Site (Mini App)
- [ ] New + → Static Site
- [ ] Подключить GitHub репозиторий
- [ ] Name: `miniapp`
- [ ] Publish Directory: `miniapp`
- [ ] Create Static Site
- [ ] Скопировать URL (например: `https://miniapp.onrender.com`)

### 2️⃣ Web Service (Бот)
- [ ] New + → Web Service
- [ ] Подключить тот же репозиторий
- [ ] Name: `telegram-bot`
- [ ] Environment: `Python 3`
- [ ] Build Command: `pip install -r requirements.txt`
- [ ] Start Command: `python bot/main.py`

### 3️⃣ Переменные окружения (в Web Service)
- [ ] `BOT_TOKEN` = `ВАШ_ТОКЕН_ОТ_BOTFATHER`
- [ ] `MINI_APP_URL` = `https://ВАШ-URL.onrender.com/index.html` (замените на реальный URL из шага 1)
- [ ] `PORT` = `8000`
- [ ] `DB_PATH` = `user.db`

### 4️⃣ Проверка
- [ ] Дождаться деплоя обоих сервисов
- [ ] Проверить логи бота (должно быть "Webhook установлен")
- [ ] Отправить `/start` боту в Telegram
- [ ] Нажать кнопку "📱 Открыть Mini App"

---

## ⚠️ Важно
- Токен НЕ должен быть в коде, только в переменных окружения!
- URL Mini App должен заканчиваться на `/index.html`
- На бесплатном плане первый запуск может занять до 1 минуты

---

Подробная инструкция: см. `DEPLOY_RENDER.md`

