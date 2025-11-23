# Файлы для деплоя на Render.com

## Созданные файлы

### Конфигурация Render
- ✅ `render.yaml` - автоматическая конфигурация для Blueprint деплоя
- ✅ `render.yaml.example` - пример конфигурации
- ✅ `Procfile` - для Heroku-совместимых платформ (опционально)
- ✅ `runtime.txt` - версия Python для Render

### Конфигурация проекта
- ✅ `bot/config.py` - обновлен для работы с Render (WEBHOOK_HOST)
- ✅ `bot/main.py` - обновлен для работы с переменной PORT от Render
- ✅ `bot/api/health.py` - health check endpoint для Render
- ✅ `bot/api/routes.py` - добавлен CORS middleware для Mini App
- ✅ `miniapp/vite.config.ts` - обновлен для production сборки

### Документация
- ✅ `DEPLOY.md` - подробная инструкция по деплою
- ✅ `QUICK_DEPLOY.md` - быстрая инструкция
- ✅ `SETUP.md` - обновлен с ссылкой на деплой

### Дополнительные файлы
- ✅ `build.sh` - скрипт сборки (опционально)
- ✅ `.gitignore` - обновлен для Render

## Что нужно сделать перед деплоем

1. **Убедитесь, что все файлы закоммичены в Git:**
   ```bash
   git add .
   git commit -m "Prepare for Render deployment"
   git push
   ```

2. **Проверьте переменные окружения:**
   - `BOT_TOKEN` - нужно установить вручную в Render Dashboard
   - Остальные переменные установятся автоматически через `render.yaml`

3. **Деплой:**
   - Используйте Blueprint деплой с `render.yaml` (рекомендуется)
   - Или создайте сервисы вручную через Dashboard (см. DEPLOY.md)

## Структура деплоя

### Bot Service (Web Service)
- **Type**: Web Service
- **Environment**: Python 3.11
- **Build**: `pip install -r requirements.txt`
- **Start**: `python bot/main.py`
- **Health Check**: `/health`
- **Port**: автоматически от Render (переменная PORT)

### Mini App (Static Site)
- **Type**: Static Site
- **Build**: `cd miniapp && npm install && npm run build`
- **Publish**: `miniapp/dist`
- **Environment Variables**: `VITE_API_URL` (устанавливается автоматически)

## Важные замечания

1. **Free Plan ограничения:**
   - Сервисы "засыпают" после 15 минут неактивности
   - Первый запрос после "сна" может занять 30-60 секунд

2. **База данных:**
   - SQLite файл хранится в файловой системе
   - На Free Plan данные могут быть потеряны при перезапуске
   - Для production рекомендуется PostgreSQL

3. **Webhook:**
   - Устанавливается автоматически при деплое
   - URL формируется как: `https://your-service.onrender.com/webhook/{BOT_TOKEN}`

4. **CORS:**
   - Настроен для работы Mini App с API
   - Разрешен доступ с любого домена (*)

## Проверка после деплоя

1. ✅ Health check: `https://your-bot.onrender.com/health`
2. ✅ API работает: `https://your-bot.onrender.com/api/me` (требует X-Chat-Id)
3. ✅ Mini App открывается: `https://your-miniapp.onrender.com`
4. ✅ Бот отвечает в Telegram
5. ✅ Mini App открывается из бота

## Troubleshooting

Если что-то не работает, проверьте:
- Логи в Render Dashboard
- Переменные окружения
- Health check endpoint
- CORS настройки
- Webhook статус в логах бота

