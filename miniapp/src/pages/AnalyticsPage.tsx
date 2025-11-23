import { useEffect, useState } from 'react'
import { useAuth } from '../hooks/useAuth'
import apiClient from '../api/client'

interface Analytics {
  total_tasks: number
  completed_tasks: number
  material_costs: number
  salary_total: number
  sales_total: number
  profit: number
}

export default function AnalyticsPage() {
  const { user } = useAuth()
  const [analytics, setAnalytics] = useState<Analytics | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (user?.role === 'admin') {
      loadAnalytics()
    }
  }, [user])

  const loadAnalytics = async () => {
    try {
      setLoading(true)
      const response = await apiClient.get('/api/analytics')
      setAnalytics(response.data)
    } catch (error) {
      console.error('Error loading analytics:', error)
    } finally {
      setLoading(false)
    }
  }

  if (user?.role !== 'admin') {
    return (
      <div className="p-4">
        <div className="text-center text-textTertiary py-8">
          Доступ запрещен
        </div>
      </div>
    )
  }

  if (loading) {
    return (
      <div className="p-4">
        <div className="text-textSecondary text-center">Загрузка...</div>
      </div>
    )
  }

  if (!analytics) {
    return (
      <div className="p-4">
        <div className="text-center text-textTertiary py-8">
          Нет данных
        </div>
      </div>
    )
  }

  const completionRate =
    analytics.total_tasks > 0
      ? ((analytics.completed_tasks / analytics.total_tasks) * 100).toFixed(1)
      : 0

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">Аналитика</h1>

      {/* Карточки метрик */}
      <div className="grid grid-cols-2 gap-3 mb-6">
        <div className="bg-surfaceSecondary rounded-xl p-4 border border-surfaceTertiary">
          <div className="text-textSecondary text-sm mb-1">Задач всего</div>
          <div className="text-2xl font-bold">{analytics.total_tasks}</div>
        </div>

        <div className="bg-surfaceSecondary rounded-xl p-4 border border-surfaceTertiary">
          <div className="text-textSecondary text-sm mb-1">Выполнено</div>
          <div className="text-2xl font-bold text-success">
            {analytics.completed_tasks}
          </div>
          <div className="text-textTertiary text-xs mt-1">
            {completionRate}%
          </div>
        </div>

        <div className="bg-surfaceSecondary rounded-xl p-4 border border-surfaceTertiary">
          <div className="text-textSecondary text-sm mb-1">Затраты на материалы</div>
          <div className="text-xl font-bold text-warning">
            {analytics.material_costs.toFixed(2)} ₽
          </div>
        </div>

        <div className="bg-surfaceSecondary rounded-xl p-4 border border-surfaceTertiary">
          <div className="text-textSecondary text-sm mb-1">Начисления ЗП</div>
          <div className="text-xl font-bold text-warning">
            {analytics.salary_total.toFixed(2)} ₽
          </div>
        </div>
      </div>

      {/* Продажи и прибыль */}
      <div className="space-y-3 mb-6">
        <div className="bg-surfaceSecondary rounded-xl p-4 border border-surfaceTertiary">
          <div className="text-textSecondary text-sm mb-1">Продажи</div>
          <div className="text-2xl font-bold text-success">
            {analytics.sales_total.toFixed(2)} ₽
          </div>
        </div>

        <div className="bg-surfaceSecondary rounded-xl p-4 border border-accent">
          <div className="text-textSecondary text-sm mb-1">Прибыль</div>
          <div
            className={`text-3xl font-bold ${
              analytics.profit >= 0 ? 'text-success' : 'text-danger'
            }`}
          >
            {analytics.profit >= 0 ? '+' : ''}
            {analytics.profit.toFixed(2)} ₽
          </div>
        </div>
      </div>

      {/* Дополнительная информация */}
      <div className="text-textTertiary text-sm text-center">
        Данные за текущий месяц
      </div>
    </div>
  )
}

