import axios from 'axios'

// В production используем относительные пути, в dev - localhost
const API_BASE_URL = import.meta.env.VITE_API_URL || (import.meta.env.DEV ? 'http://localhost:8000' : '')

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Получаем chat_id из Telegram WebApp или localStorage
const getChatId = (): string => {
  const tg = (window as any).Telegram?.WebApp
  if (tg?.initDataUnsafe?.user?.id) {
    return tg.initDataUnsafe.user.id.toString()
  }
  return localStorage.getItem('test_chat_id') || '1'
}

// Добавляем chat_id в заголовки каждого запроса
apiClient.interceptors.request.use((config) => {
  const chatId = getChatId()
  config.headers['X-Chat-Id'] = chatId
  return config
})

export default apiClient
