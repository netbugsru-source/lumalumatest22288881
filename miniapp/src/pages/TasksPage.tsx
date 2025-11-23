import { useEffect, useState } from 'react'
import { useAuth } from '../hooks/useAuth'
import apiClient from '../api/client'

interface Task {
  id: number
  title: string
  description?: string
  task_type: 'production' | 'service'
  status: 'pending' | 'completed'
  salary_amount: number
  deadline?: string
  product_name?: string
  assigned_name?: string
}

export default function TasksPage() {
  const { user } = useAuth()
  const [tasks, setTasks] = useState<Task[]>([])
  const [loading, setLoading] = useState(true)
  const [filter, setFilter] = useState<'all' | 'pending' | 'completed'>('all')

  useEffect(() => {
    loadTasks()
  }, [filter])

  const loadTasks = async () => {
    try {
      setLoading(true)
      const params = filter !== 'all' ? { status: filter } : {}
      const response = await apiClient.get('/api/tasks', { params })
      setTasks(response.data.tasks || [])
    } catch (error) {
      console.error('Error loading tasks:', error)
    } finally {
      setLoading(false)
    }
  }

  const completeTask = async (taskId: number) => {
    try {
      await apiClient.post('/api/tasks/complete', { task_id: taskId })
      loadTasks()
    } catch (error) {
      console.error('Error completing task:', error)
      alert('Ошибка при завершении задачи')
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
      <h1 className="text-2xl font-bold mb-4">Мои задачи</h1>

      {/* Фильтры */}
      <div className="flex gap-2 mb-4">
        {(['all', 'pending', 'completed'] as const).map((f) => (
          <button
            key={f}
            onClick={() => setFilter(f)}
            className={`px-4 py-2 rounded-lg ${
              filter === f
                ? 'bg-accent text-white'
                : 'bg-surfaceSecondary text-textSecondary'
            }`}
          >
            {f === 'all' ? 'Все' : f === 'pending' ? 'В работе' : 'Выполнено'}
          </button>
        ))}
      </div>

      {/* Список задач */}
      <div className="space-y-3">
        {tasks.length === 0 ? (
          <div className="text-center text-textTertiary py-8">
            Нет задач
          </div>
        ) : (
          tasks.map((task) => (
            <div
              key={task.id}
              className="bg-surfaceSecondary rounded-xl p-4 border border-surfaceTertiary"
            >
              <div className="flex justify-between items-start mb-2">
                <div className="flex-1">
                  <h3 className="font-semibold text-lg mb-1">{task.title}</h3>
                  {task.description && (
                    <p className="text-textSecondary text-sm mb-2">
                      {task.description}
                    </p>
                  )}
                  {task.product_name && (
                    <div className="text-textTertiary text-xs mb-1">
                      Товар: {task.product_name}
                    </div>
                  )}
                  <div className="flex items-center gap-3 text-sm">
                    <span className="text-textTertiary">
                      {task.task_type === 'production' ? 'Производство' : 'Услуга'}
                    </span>
                    <span className="text-accent font-semibold">
                      +{task.salary_amount} ₽
                    </span>
                    {task.deadline && (
                      <span className="text-textTertiary">
                        До: {new Date(task.deadline).toLocaleDateString('ru-RU')}
                      </span>
                    )}
                  </div>
                </div>
                {task.status === 'pending' && (
                  <button
                    onClick={() => completeTask(task.id)}
                    className="ml-3 px-4 py-2 bg-success text-white rounded-lg text-sm font-medium"
                  >
                    Выполнить
                  </button>
                )}
              </div>
              {task.status === 'completed' && (
                <div className="mt-2 text-success text-sm">✓ Выполнено</div>
              )}
            </div>
          ))
        )}
      </div>

      {/* Кнопка создания задачи (для manager/admin) */}
      {(user?.role === 'admin' || user?.role === 'manager') && (
        <button
          onClick={() => {
            // TODO: Открыть модальное окно создания задачи
            alert('Создание задачи - в разработке')
          }}
          className="fixed bottom-24 right-4 w-14 h-14 bg-accent text-white rounded-full flex items-center justify-center text-2xl shadow-lg"
        >
          +
        </button>
      )}
    </div>
  )
}

