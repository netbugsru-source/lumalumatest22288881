import { useEffect, useState } from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { initData } from '@twa-dev/sdk'
import Layout from './components/Layout'
import TasksPage from './pages/TasksPage'
import MaterialsPage from './pages/MaterialsPage'
import SalesPage from './pages/SalesPage'
import SalaryPage from './pages/SalaryPage'
import AnalyticsPage from './pages/AnalyticsPage'
import { useAuth } from './hooks/useAuth'
import { AuthContext } from './contexts/AuthContext'

function App() {
  const [user, setUser] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Получаем данные из Telegram WebApp
    const tg = (window as any).Telegram?.WebApp
    if (tg) {
      tg.ready()
      tg.expand()
      
      // Получаем chat_id из initData
      const initData = tg.initDataUnsafe
      if (initData?.user?.id) {
        // Авторизуем пользователя
        fetchUser(initData.user.id)
      } else {
        setLoading(false)
      }
    } else {
      // Для разработки - используем тестовый chat_id
      const testChatId = localStorage.getItem('test_chat_id') || '1'
      fetchUser(parseInt(testChatId))
    }
  }, [])

  const fetchUser = async (chatId: number) => {
    try {
      const response = await fetch('/api/me', {
        headers: {
          'X-Chat-Id': chatId.toString()
        }
      })
      if (response.ok) {
        const userData = await response.json()
        setUser(userData)
      }
    } catch (error) {
      console.error('Auth error:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen bg-background">
        <div className="text-textSecondary">Загрузка...</div>
      </div>
    )
  }

  if (!user) {
    return (
      <div className="flex items-center justify-center min-h-screen bg-background">
        <div className="text-center p-6">
          <div className="text-textSecondary mb-4">Не удалось авторизоваться</div>
          <div className="text-textTertiary text-sm">Пожалуйста, откройте приложение через Telegram</div>
        </div>
      </div>
    )
  }

  return (
    <AuthContext.Provider value={{ user, setUser }}>
      <BrowserRouter>
        <Layout>
          <Routes>
            <Route path="/" element={<Navigate to="/tasks" replace />} />
            <Route path="/tasks" element={<TasksPage />} />
            <Route path="/materials" element={<MaterialsPage />} />
            <Route path="/sales" element={<SalesPage />} />
            <Route path="/salary" element={<SalaryPage />} />
            {user.role === 'admin' && (
              <Route path="/analytics" element={<AnalyticsPage />} />
            )}
          </Routes>
        </Layout>
      </BrowserRouter>
    </AuthContext.Provider>
  )
}

export default App

