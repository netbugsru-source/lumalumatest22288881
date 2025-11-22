# Скрипт для загрузки проекта на GitHub
# Запустите этот скрипт после установки Git

Write-Host "=== Загрузка проекта на GitHub ===" -ForegroundColor Green
Write-Host ""

# Проверка наличия Git
try {
    $gitVersion = git --version
    Write-Host "Git найден: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "ОШИБКА: Git не установлен!" -ForegroundColor Red
    Write-Host "Скачайте Git с https://git-scm.com/download/win" -ForegroundColor Yellow
    Write-Host "После установки перезапустите этот скрипт." -ForegroundColor Yellow
    pause
    exit
}

Write-Host ""
Write-Host "Инициализация Git репозитория..." -ForegroundColor Cyan
git init

Write-Host "Добавление файлов..." -ForegroundColor Cyan
git add .

Write-Host "Создание коммита..." -ForegroundColor Cyan
git commit -m "Initial commit: Telegram bot with Mini App"

Write-Host "Добавление remote репозитория..." -ForegroundColor Cyan
# Удаляем существующий remote, если есть
git remote remove origin 2>$null
git remote add origin https://github.com/netbugsru-source/lumalumatest22288881.git

Write-Host "Переименование ветки в main..." -ForegroundColor Cyan
git branch -M main

Write-Host ""
Write-Host "=== Готово к загрузке! ===" -ForegroundColor Green
Write-Host ""
Write-Host "Теперь выполните команду для загрузки:" -ForegroundColor Yellow
Write-Host "  git push -u origin main" -ForegroundColor White
Write-Host ""
Write-Host "Если потребуется авторизация:" -ForegroundColor Yellow
Write-Host "  - Username: ваш GitHub username" -ForegroundColor White
Write-Host "  - Password: Personal Access Token (не пароль!)" -ForegroundColor White
Write-Host ""
Write-Host "Создать токен: GitHub -> Settings -> Developer settings -> Personal access tokens" -ForegroundColor Cyan
Write-Host ""

$push = Read-Host "Загрузить сейчас? (y/n)"
if ($push -eq "y" -or $push -eq "Y") {
    Write-Host "Загрузка на GitHub..." -ForegroundColor Cyan
    git push -u origin main
    Write-Host ""
    Write-Host "=== Готово! ===" -ForegroundColor Green
    Write-Host "Проверьте репозиторий: https://github.com/netbugsru-source/lumalumatest22288881" -ForegroundColor Cyan
} else {
    Write-Host "Выполните команду вручную: git push -u origin main" -ForegroundColor Yellow
}

pause

