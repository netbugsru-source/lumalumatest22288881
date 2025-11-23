import { ReactNode } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import { useAuth } from '../hooks/useAuth'

interface LayoutProps {
  children: ReactNode
}

export default function Layout({ children }: LayoutProps) {
  const location = useLocation()
  const navigate = useNavigate()
  const { user } = useAuth()

  const tabs = [
    { path: '/tasks', icon: '📋', label: 'Задачи' },
    { path: '/materials', icon: '📦', label: 'Материалы' },
    { path: '/sales', icon: '💰', label: 'Продажи' },
    { path: '/salary', icon: '💵', label: 'ЗП' },
  ]

  if (user?.role === 'admin') {
    tabs.push({ path: '/analytics', icon: '📊', label: 'Аналитика' })
  }

  return (
    <div className="flex flex-col min-h-screen bg-background">
      {/* Основной контент */}
      <main className="flex-1 pb-20">
        {children}
      </main>

      {/* Нижняя навигация */}
      <nav className="fixed bottom-0 left-0 right-0 bg-surface border-t border-surfaceTertiary safe-area-bottom">
        <div className="flex justify-around items-center h-16">
          {tabs.map((tab) => {
            const isActive = location.pathname === tab.path
            return (
              <button
                key={tab.path}
                onClick={() => navigate(tab.path)}
                className={`flex flex-col items-center justify-center flex-1 h-full ${
                  isActive ? 'text-accent' : 'text-textTertiary'
                }`}
              >
                <span className="text-2xl mb-1">{tab.icon}</span>
                <span className="text-xs font-medium">{tab.label}</span>
              </button>
            )
          })}
        </div>
      </nav>
    </div>
  )
}

