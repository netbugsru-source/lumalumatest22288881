# Инструкция по загрузке на GitHub

## Репозиторий
`netbugsru-source/lumalumatest22288881`

## Шаги для загрузки

### 1. Инициализация Git (если еще не инициализирован)

```bash
git init
```

### 2. Добавление всех файлов

```bash
git add .
```

### 3. Первый коммит

```bash
git commit -m "Initial commit: Production management system with Telegram Bot and Mini App"
```

### 4. Подключение к удаленному репозиторию

```bash
git remote add origin https://github.com/netbugsru-source/lumalumatest22288881.git
```

### 5. Загрузка на GitHub

```bash
git branch -M main
git push -u origin main
```

## Если репозиторий уже существует и нужно обновить

```bash
git add .
git commit -m "Update: Prepare for Render deployment"
git push
```

## Проверка статуса

```bash
git status
```

## Просмотр удаленных репозиториев

```bash
git remote -v
```

## Важно!

Перед загрузкой убедитесь, что:
- ✅ Файл `.env` не загружается (уже в .gitignore)
- ✅ База данных `proizvodstvo.db` не загружается (уже в .gitignore)
- ✅ Все секретные данные (токены) не в коде, а в переменных окружения

