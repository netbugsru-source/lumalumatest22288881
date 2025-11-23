#!/bin/bash

echo "========================================"
echo "Настройка Git репозитория"
echo "========================================"
echo ""

echo "Инициализация Git..."
git init

echo ""
echo "Добавление файлов..."
git add .

echo ""
echo "Создание первого коммита..."
git commit -m "Initial commit: Production management system with Telegram Bot and Mini App"

echo ""
echo "Подключение к удаленному репозиторию..."
git remote add origin https://github.com/netbugsru-source/lumalumatest22288881.git

echo ""
echo "Установка ветки main..."
git branch -M main

echo ""
echo "========================================"
echo "Готово! Теперь выполните:"
echo "git push -u origin main"
echo "========================================"

