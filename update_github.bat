@echo off
chcp 65001 >nul
echo ========================================
echo   Обновление проекта на GitHub
echo ========================================
echo.

REM Проверка наличия Git
git --version >nul 2>&1
if errorlevel 1 (
    echo [ОШИБКА] Git не установлен!
    echo.
    echo Установите Git: https://git-scm.com/download/win
    echo Или используйте GitHub Desktop: https://desktop.github.com
    echo.
    pause
    exit /b
)

echo [OK] Git найден
echo.

REM Переход в директорию проекта
cd /d "%~dp0"

REM Проверка, инициализирован ли репозиторий
if not exist ".git" (
    echo [ИНИЦИАЛИЗАЦИЯ] Git репозиторий не найден, инициализируем...
    git init
    git branch -M main
    git remote remove origin 2>nul
    git remote add origin https://github.com/netbugsru-source/lumalumatest22288881.git
    echo [OK] Репозиторий инициализирован
    echo.
)

REM Проверка remote
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo [НАСТРОЙКА] Добавление remote репозитория...
    git remote add origin https://github.com/netbugsru-source/lumalumatest22288881.git
    echo [OK] Remote добавлен
    echo.
)

echo [ПРОВЕРКА] Статус репозитория:
git status --short
echo.

REM Проверка, есть ли изменения
git diff --quiet --exit-code
if errorlevel 1 (
    echo [ИЗМЕНЕНИЯ] Обнаружены изменения
) else (
    git diff --cached --quiet --exit-code
    if errorlevel 1 (
        echo [ИЗМЕНЕНИЯ] Обнаружены изменения в staging area
    ) else (
        echo [ИНФО] Нет изменений для коммита
        echo.
        echo Проверьте статус: git status
        pause
        exit /b
    )
)

echo.
set /p commit_msg="Введите сообщение коммита (или Enter для стандартного): "
if "%commit_msg%"=="" (
    set commit_msg=Update: изменения в проекте
)

echo.
echo [ДОБАВЛЕНИЕ] Добавление всех изменений...
git add .

echo.
echo [КОММИТ] Создание коммита: %commit_msg%
git commit -m "%commit_msg%"

if errorlevel 1 (
    echo.
    echo [ОШИБКА] Не удалось создать коммит
    echo Возможно, нет изменений для коммита
    pause
    exit /b
)

echo.
echo [ЗАГРУЗКА] Отправка на GitHub...
git push origin main

if errorlevel 1 (
    echo.
    echo [ОШИБКА] Не удалось загрузить на GitHub
    echo.
    echo Возможные причины:
    echo   1. Нет авторизации (нужен Personal Access Token)
    echo   2. Remote не настроен правильно
    echo   3. Нет прав на запись в репозиторий
    echo.
    echo Попробуйте:
    echo   git remote -v
    echo   git push -u origin main
    echo.
    echo Создать токен: GitHub -^> Settings -^> Developer settings -^> Personal access tokens
) else (
    echo.
    echo ========================================
    echo   [УСПЕХ] Проект обновлен на GitHub!
    echo ========================================
    echo.
    echo Репозиторий: https://github.com/netbugsru-source/lumalumatest22288881
    echo.
)

echo.
pause

