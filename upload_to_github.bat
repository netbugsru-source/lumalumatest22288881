@echo off
chcp 65001 >nul
echo === Загрузка проекта на GitHub ===
echo.

REM Проверка наличия Git
git --version >nul 2>&1
if errorlevel 1 (
    echo ОШИБКА: Git не установлен!
    echo Скачайте Git с https://git-scm.com/download/win
    echo После установки перезапустите этот скрипт.
    pause
    exit /b
)

echo Git найден
echo.
echo Инициализация Git репозитория...
git init

echo Добавление файлов...
git add .

echo Создание коммита...
git commit -m "Initial commit: Telegram bot with Mini App"

echo Добавление remote репозитория...
git remote remove origin 2>nul
git remote add origin https://github.com/netbugsru-source/lumalumatest22288881.git

echo Переименование ветки в main...
git branch -M main

echo.
echo === Готово к загрузке! ===
echo.
echo Теперь выполните команду для загрузки:
echo   git push -u origin main
echo.
echo Если потребуется авторизация:
echo   - Username: ваш GitHub username
echo   - Password: Personal Access Token (не пароль!)
echo.
echo Создать токен: GitHub -^> Settings -^> Developer settings -^> Personal access tokens
echo.

set /p push="Загрузить сейчас? (y/n): "
if /i "%push%"=="y" (
    echo Загрузка на GitHub...
    git push -u origin main
    echo.
    echo === Готово! ===
    echo Проверьте репозиторий: https://github.com/netbugsru-source/lumalumatest22288881
) else (
    echo Выполните команду вручную: git push -u origin main
)

pause

