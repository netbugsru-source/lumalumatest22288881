# Пошаговая инструкция по деплою на Render.com

## Ваш токен бота

⚠️ **ВАЖНО**: Токен нужно добавить в переменные окружения на Render, а НЕ в код!

Получите токен у [@BotFather](https://t.me/BotFather) и добавьте его в переменные окружения на Render.

---

## Шаг 1: Подготовка репозитория

1. **Создайте репозиторий на GitHub:**
   - Перейдите на [github.com](https://github.com)
   - Создайте новый репозиторий (например, `telegram-bot-miniapp`)
   - НЕ добавляйте README, .gitignore или лицензию (они уже есть в проекте)

2. **Загрузите файлы в репозиторий:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/ВАШ_USERNAME/telegram-bot-miniapp.git
   git push -u origin main
   ```

---

## Шаг 2: Создание Static Site для Mini App

1. **Войдите в Render.com:**
   - Перейдите на [render.com](https://render.com)
   - Войдите или зарегистрируйтесь (можно через GitHub)

2. **Создайте новый Static Site:**
   - Нажмите "New +" → "Static Site"
   - Подключите ваш GitHub репозиторий

3. **Настройки Static Site:**
   - **Name**: `miniapp` (или любое другое имя)
   - **Branch**: `main` (или ваша основная ветка)
   - **Root Directory**: (оставьте пустым)
   - **Build Command**: (оставьте пустым)
   - **Publish Directory**: `miniapp`
   - **Plan**: Free

4. **Нажмите "Create Static Site"**

5. **Дождитесь деплоя** (обычно 1-2 минуты)

6. **Скопируйте URL вашего Static Site:**
   - Он будет выглядеть как: `https://miniapp.onrender.com`
   - **ВАЖНО**: Запишите этот URL, он понадобится на следующем шаге!

---

## Шаг 3: Создание Web Service для бота

1. **Создайте новый Web Service:**
   - Нажмите "New +" → "Web Service"
   - Подключите тот же GitHub репозиторий

2. **Настройки Web Service:**
   - **Name**: `telegram-bot` (или любое другое имя)
   - **Region**: Выберите ближайший (например, Frankfurt)
   - **Branch**: `main` (или ваша основная ветка)
   - **Root Directory**: (оставьте пустым)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot/main.py`
   - **Plan**: Free

3. **Добавьте переменные окружения:**
   
   Нажмите "Advanced" → "Add Environment Variable" и добавьте:

   | Key | Value |
   |-----|-------|
   | `BOT_TOKEN` | `ВАШ_ТОКЕН_ОТ_BOTFATHER` |
   | `MINI_APP_URL` | `https://ВАШ-MINIAPP-URL.onrender.com/index.html` |
   | `PORT` | `8000` |
   | `DB_PATH` | `user.db` |

   ⚠️ **ВАЖНО**: 
   - Замените `ВАШ-MINIAPP-URL` на реальный URL из Шага 2
   - Например, если ваш Static Site: `https://miniapp.onrender.com`, то `MINI_APP_URL` должен быть: `https://miniapp.onrender.com/index.html`

4. **Нажмите "Create Web Service"**

5. **Дождитесь деплоя** (обычно 2-3 минуты)

---

## Шаг 4: Настройка вебхука (автоматически)

Render автоматически установит переменную `RENDER_EXTERNAL_URL` для вашего Web Service. Бот автоматически использует её для настройки вебхука при запуске.

---

## Шаг 5: Проверка работы

1. **Проверьте логи бота:**
   - В Render Dashboard откройте ваш Web Service
   - Перейдите на вкладку "Logs"
   - Должны увидеть: "Webhook установлен: https://..." или "Используется polling режим"

2. **Протестируйте бота:**
   - Откройте Telegram
   - Найдите вашего бота (по username, который вы указали при создании у @BotFather)
   - Отправьте команду `/start`
   - Должно прийти приветственное сообщение с кнопкой
   - Нажмите на кнопку "📱 Открыть Mini App"
   - Mini App должно открыться и показать информацию о вашем аккаунте

---

## Устранение проблем

### Бот не отвечает
- Проверьте логи в Render Dashboard
- Убедитесь, что токен правильный
- Проверьте, что `MINI_APP_URL` указан правильно (с `/index.html` в конце)

### Mini App не открывается
- Убедитесь, что Static Site задеплоен успешно
- Проверьте, что `MINI_APP_URL` в переменных окружения правильный
- URL должен быть полным: `https://miniapp.onrender.com/index.html`

### Ошибки в логах
- Проверьте, что все зависимости установлены (см. логи Build)
- Убедитесь, что Python версия правильная (3.11+)
- Проверьте синтаксис в файлах

---

## Обновление кода

После изменений в коде:

1. Закоммитьте изменения:
   ```bash
   git add .
   git commit -m "Описание изменений"
   git push
   ```

2. Render автоматически задеплоит обновления (обычно 1-2 минуты)

---

## Важные замечания

- ⚠️ **НЕ коммитьте токен в Git!** Он должен быть только в переменных окружения на Render
- 🔒 Токен уже добавлен в `.gitignore`, но будьте осторожны
- 💰 На бесплатном плане Render может "засыпать" после 15 минут неактивности (первый запрос может быть медленным)
- 📊 База данных хранится в файле `user.db` на сервере Render (на бесплатном плане данные могут быть потеряны при перезапуске)

---

## Готово! 🎉

Ваш бот и Mini App должны быть доступны и работать!

