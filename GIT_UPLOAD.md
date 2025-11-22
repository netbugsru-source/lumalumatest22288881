# Инструкция по загрузке проекта на GitHub

## Ваш репозиторий
```
https://github.com/netbugsru-source/lumalumatest22288881.git
```

## Ваш токен бота (для Render)
```
7399975476:AAGXZhNE2WHzWDy3mkvDYzGtHDF9OetsSFM
```
⚠️ **НЕ загружайте токен в GitHub!** Он должен быть только в переменных окружения на Render.

---

## Способ 1: Через командную строку (если Git установлен)

### Шаг 1: Установите Git (если не установлен)
Скачайте с [git-scm.com](https://git-scm.com/download/win) и установите.

### Шаг 2: Откройте терминал в папке проекта
```bash
cd "C:\Users\AVT\Desktop\CursorAPP\DEploytest CURSOR"
```

### Шаг 3: Инициализируйте Git репозиторий
```bash
git init
```

### Шаг 4: Добавьте все файлы
```bash
git add .
```

### Шаг 5: Сделайте первый коммит
```bash
git commit -m "Initial commit: Telegram bot with Mini App"
```

### Шаг 6: Добавьте remote репозиторий
```bash
git remote add origin https://github.com/netbugsru-source/lumalumatest22288881.git
```

### Шаг 7: Переименуйте ветку в main (если нужно)
```bash
git branch -M main
```

### Шаг 8: Загрузите на GitHub
```bash
git push -u origin main
```

Если потребуется авторизация, используйте:
- **Username**: ваш GitHub username
- **Password**: Personal Access Token (не пароль от аккаунта!)

---

## Способ 2: Через GitHub Desktop (рекомендуется)

1. **Скачайте GitHub Desktop:**
   - Перейдите на [desktop.github.com](https://desktop.github.com)
   - Скачайте и установите

2. **Войдите в GitHub Desktop:**
   - Войдите в свой аккаунт GitHub

3. **Добавьте репозиторий:**
   - File → Add Local Repository
   - Выберите папку: `C:\Users\AVT\Desktop\CursorAPP\DEploytest CURSOR`
   - Нажмите "Add repository"

4. **Опубликуйте репозиторий:**
   - Нажмите "Publish repository"
   - Убедитесь, что URL: `https://github.com/netbugsru-source/lumalumatest22288881.git`
   - Снимите галочку "Keep this code private" (если хотите публичный репозиторий)
   - Нажмите "Publish repository"

5. **Сделайте коммит и push:**
   - Введите сообщение коммита: "Initial commit: Telegram bot with Mini App"
   - Нажмите "Commit to main"
   - Нажмите "Push origin"

---

## Способ 3: Через веб-интерфейс GitHub

1. **Откройте репозиторий:**
   - Перейдите на [https://github.com/netbugsru-source/lumalumatest22288881](https://github.com/netbugsru-source/lumalumatest22288881)

2. **Загрузите файлы:**
   - Нажмите "uploading an existing file"
   - Перетащите все файлы из папки проекта
   - Введите сообщение коммита: "Initial commit: Telegram bot with Mini App"
   - Нажмите "Commit changes"

---

## Проверка после загрузки

После загрузки проверьте, что в репозитории есть:
- ✅ Папка `bot/` с файлами `main.py` и `database.py`
- ✅ Папка `miniapp/` с файлами `index.html`, `styles.css`, `app.js`
- ✅ Файлы `requirements.txt`, `runtime.txt`, `render.yaml`
- ✅ Файлы документации: `README.md`, `DEPLOY_RENDER.md`, и т.д.
- ✅ Файл `.gitignore`

⚠️ **Убедитесь, что токен НЕ попал в репозиторий!**

---

## После загрузки на GitHub

1. Перейдите к деплою на Render (см. `DEPLOY_RENDER.md`)
2. При настройке переменных окружения на Render используйте ваш токен:
   ```
   7399975476:AAGXZhNE2WHzWDy3mkvDYzGtHDF9OetsSFM
   ```

---

## Если возникли проблемы

### Ошибка авторизации
- Используйте Personal Access Token вместо пароля
- Создайте токен: GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)

### Ошибка "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/netbugsru-source/lumalumatest22288881.git
```

### Ошибка "failed to push"
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

