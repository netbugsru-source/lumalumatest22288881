# Инструкция по установке и запуску

## Требования

- Python 3.10+
- Node.js 18+
- Telegram Bot Token (получить у @BotFather)

## Установка

### 1. Настройка Telegram Bot

1. Создайте бота через @BotFather в Telegram
2. Получите токен бота
3. Создайте файл `.env` в корне проекта:

```env
BOT_TOKEN=your_bot_token_here
MINIAPP_URL=http://localhost:5173
```

### 2. Установка Python зависимостей

```bash
pip install -r requirements.txt
```

### 3. Установка Node.js зависимостей

```bash
cd miniapp
npm install
```

### 4. Запуск

#### Запуск бота (в одном терминале):

```bash
python bot/main.py
```

#### Запуск Mini App (в другом терминале):

```bash
cd miniapp
npm run dev
```

### 5. Настройка Mini App в Telegram

1. Откройте @BotFather
2. Выберите вашего бота
3. Выберите "Bot Settings" → "Menu Button"
4. Установите URL: `http://localhost:5173` (для разработки) или ваш production URL

## Первый запуск

1. Запустите бота
2. Откройте бота в Telegram
3. Отправьте команду `/start`
4. Первый пользователь автоматически получит роль `admin`
5. Нажмите кнопку "Открыть приложение" для доступа к Mini App

## Production развертывание

Подробная инструкция по деплою на Render.com находится в файле [DEPLOY.md](DEPLOY.md)

### Краткая инструкция:

1. Создайте два сервиса на Render:
   - **Web Service** для бота (Python)
   - **Static Site** для Mini App (React)

2. Установите переменные окружения (см. DEPLOY.md)

3. Настройте Telegram Bot через @BotFather

4. Готово!

**Важно**: На Free Plan сервисы "засыпают" после 15 минут неактивности. Для production используйте Paid Plan.

## Структура базы данных

База данных `proizvodstvo.db` создается автоматически при первом запуске.

Основные таблицы:
- `users` - сотрудники
- `materials` - материалы
- `products` - товары
- `product_material_norms` - нормы расхода материалов
- `tasks` - задачи
- `material_transactions` - движение материалов
- `salary_accruals` - начисления ЗП
- `sales` - продажи

## Роли пользователей

- **admin** - Все права, вся аналитика
- **manager** - Задачи (создание), материалы (приход), продажи
- **master** - Свои задачи, продажи, приход материалов
- **storekeeper** - Свои задачи, продажи, приход материалов

