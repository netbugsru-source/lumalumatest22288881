import { useEffect, useState } from 'react'
import { useAuth } from '../hooks/useAuth'
import apiClient from '../api/client'

interface SalaryAccrual {
  id: number
  amount: number
  task_title: string
  accrued_at: string
}

export default function SalaryPage() {
  const { user } = useAuth()
  const [accruals, setAccruals] = useState<SalaryAccrual[]>([])
  const [loading, setLoading] = useState(true)
  const [total, setTotal] = useState(0)

  useEffect(() => {
    loadSalary()
  }, [])

  const loadSalary = async () => {
    try {
      setLoading(true)
      const response = await apiClient.get('/api/salary')
      const data = response.data.accruals || []
      setAccruals(data)
      setTotal(data.reduce((sum: number, acc: SalaryAccrual) => sum + acc.amount, 0))
    } catch (error) {
      console.error('Error loading salary:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="p-4">
        <div className="text-textSecondary text-center">Загрузка...</div>
      </div>
    )
  }

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">Мои начисления</h1>

      {/* Общая сумма */}
      <div className="bg-surfaceSecondary rounded-xl p-6 mb-4 border border-surfaceTertiary">
        <div className="text-textSecondary text-sm mb-1">Всего начислено</div>
        <div className="text-3xl font-bold text-accent">{total.toFixed(2)} ₽</div>
      </div>

      {/* Список начислений */}
      <div className="space-y-3">
        {accruals.length === 0 ? (
          <div className="text-center text-textTertiary py-8">
            Нет начислений
          </div>
        ) : (
          accruals.map((accrual) => (
            <div
              key={accrual.id}
              className="bg-surfaceSecondary rounded-xl p-4 border border-surfaceTertiary"
            >
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <h3 className="font-semibold mb-1">{accrual.task_title}</h3>
                  <div className="text-textTertiary text-sm">
                    {new Date(accrual.accrued_at).toLocaleDateString('ru-RU', {
                      day: 'numeric',
                      month: 'long',
                      year: 'numeric',
                    })}
                  </div>
                </div>
                <div className="text-accent font-bold text-lg">
                  +{accrual.amount.toFixed(2)} ₽
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

