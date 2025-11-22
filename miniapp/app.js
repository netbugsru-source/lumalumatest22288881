// Инициализация Telegram Web App
const tg = window.Telegram.WebApp;

// Инициализируем приложение
tg.ready();
tg.expand();

// Устанавливаем темную цветовую схему iOS 18
tg.setHeaderColor('#1c1c1e');
tg.setBackgroundColor('#000000');
tg.enableClosingConfirmation();

// Получаем данные пользователя
const user = tg.initDataUnsafe?.user || {};

// Функция для переключения вкладок
function initTabs() {
    const tabButtons = document.querySelectorAll('.tab-button');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const targetTab = button.getAttribute('data-tab');

            // Убираем активный класс у всех кнопок и контента
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));

            // Добавляем активный класс к выбранной кнопке и контенту
            button.classList.add('active');
            document.getElementById(`${targetTab}-tab`).classList.add('active');
        });
    });
}

// Функция для заполнения данных на вкладке "Общее"
function populateGeneralTab() {
    // Аватар
    const avatar = document.getElementById('avatar');
    if (user.photo_url) {
        avatar.src = user.photo_url;
    } else {
        // Используем placeholder, если фото нет
        avatar.src = 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTAwIiBoZWlnaHQ9IjEwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMTAwIiBoZWlnaHQ9IjEwMCIgZmlsbD0iI2U1ZTdlYSIvPjx0ZXh0IHg9IjUwJSIgeT0iNTAlIiBmb250LWZhbWlseT0iQXJpYWwiIGZvbnQtc2l6ZT0iNDAiIGZpbGw9IiM4ZThlOTMiIHRleHQtYW5jaG9yPSJtaWRkbGUiIGR5PSIuM2VtIj7wn5CwPC90ZXh0Pjwvc3ZnPg==';
    }

    // Полное имя
    const fullName = document.getElementById('full-name');
    const firstName = user.first_name || '';
    const lastName = user.last_name || '';
    const name = `${firstName} ${lastName}`.trim() || 'Пользователь';
    fullName.textContent = name;

    // Username
    const usernameEl = document.getElementById('username');
    if (user.username) {
        usernameEl.textContent = `@${user.username}`;
    } else {
        usernameEl.textContent = 'Username не указан';
        usernameEl.style.color = 'var(--ios-text-secondary)';
    }
}

// Функция для заполнения данных на вкладке "Подробно"
function populateDetailsTab() {
    // User ID
    const userIdEl = document.getElementById('user-id');
    userIdEl.textContent = user.id || '—';

    // Telegram Premium
    const premiumEl = document.getElementById('premium');
    if (user.is_premium) {
        premiumEl.innerHTML = '<span class="premium-badge">⭐ Premium</span>';
    } else {
        premiumEl.textContent = 'Нет';
        premiumEl.style.color = 'var(--ios-text-secondary)';
    }

    // Язык интерфейса
    const languageEl = document.getElementById('language');
    const languageCode = user.language_code || tg.initDataUnsafe?.user?.language_code || '—';
    languageEl.textContent = languageCode.toUpperCase() || '—';

    // Платформа
    const platformEl = document.getElementById('platform');
    const platform = tg.platform || '—';
    let platformName = '—';
    
    if (platform === 'ios') {
        platformName = 'iOS';
    } else if (platform === 'android') {
        platformName = 'Android';
    } else if (platform === 'web') {
        platformName = 'Web';
    } else if (platform) {
        platformName = platform.charAt(0).toUpperCase() + platform.slice(1);
    }
    
    platformEl.textContent = platformName;

    // Версия приложения
    const appVersionEl = document.getElementById('app-version');
    const version = tg.version || '—';
    appVersionEl.textContent = version || '—';
}

// Инициализация при загрузке страницы
document.addEventListener('DOMContentLoaded', () => {
    initTabs();
    populateGeneralTab();
    populateDetailsTab();

    // Обработка изменения темы (если поддерживается)
    if (tg.colorScheme) {
        tg.onEvent('themeChanged', () => {
            // Можно добавить логику для изменения темы
            console.log('Theme changed:', tg.colorScheme);
        });
    }

    // Вибрация при нажатии на вкладки (опционально)
    const tabButtons = document.querySelectorAll('.tab-button');
    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            if (tg.HapticFeedback) {
                tg.HapticFeedback.impactOccurred('light');
            }
        });
    });
});

// Обработка ошибок
window.addEventListener('error', (e) => {
    console.error('Error:', e.error);
});

