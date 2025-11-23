import { useEffect, useState } from 'react'
import { useAuth } from '../hooks/useAuth'
import apiClient from '../api/client'

export default function SalesPage() {
  const { user } = useAuth()
  const [showForm, setShowForm] = useState(false)
  const [productName, setProductName] = useState('')
  const [quantity, setQuantity] = useState('1')
  const [price, setPrice] = useState('')
  const [notes, setNotes] = useState('')

  const handleCreateSale = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!productName || !price) {
      alert('Заполните обязательные поля')
      return
    }

    try {
      await apiClient.post('/api/sales', {
        product_name: productName,
        quantity: parseInt(quantity),
        price: parseFloat(price),
        notes: notes || undefined,
      })
      setShowForm(false)
      setProductName('')
      setQuantity('1')
      setPrice('')
      setNotes('')
      alert('Продажа оформлена')
    } catch (error) {
      console.error('Error creating sale:', error)
      alert('Ошибка при оформлении продажи')
    }
  }

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">Продажи</h1>

      <button
        onClick={() => setShowForm(!showForm)}
        className="w-full py-3 bg-accent text-white rounded-xl font-medium mb-4"
      >
        {showForm ? 'Отмена' : 'Оформить продажу'}
      </button>

      {showForm && (
        <form onSubmit={handleCreateSale} className="bg-surfaceSecondary rounded-xl p-4">
          <h3 className="font-semibold mb-4">Новая продажа</h3>

          <div className="mb-4">
            <label className="block text-sm text-textSecondary mb-2">
              Название товара *
            </label>
            <input
              type="text"
              value={productName}
              onChange={(e) => setProductName(e.target.value)}
              className="w-full bg-surface rounded-lg p-3 text-white border border-surfaceTertiary"
              placeholder="Например: Диван угловой"
              required
            />
          </div>

          <div className="mb-4">
            <label className="block text-sm text-textSecondary mb-2">
              Количество
            </label>
            <input
              type="number"
              value={quantity}
              onChange={(e) => setQuantity(e.target.value)}
              className="w-full bg-surface rounded-lg p-3 text-white border border-surfaceTertiary"
              min="1"
              required
            />
          </div>

          <div className="mb-4">
            <label className="block text-sm text-textSecondary mb-2">
              Цена (₽) *
            </label>
            <input
              type="number"
              step="0.01"
              value={price}
              onChange={(e) => setPrice(e.target.value)}
              className="w-full bg-surface rounded-lg p-3 text-white border border-surfaceTertiary"
              placeholder="0.00"
              required
            />
          </div>

          <div className="mb-4">
            <label className="block text-sm text-textSecondary mb-2">
              Примечания
            </label>
            <textarea
              value={notes}
              onChange={(e) => setNotes(e.target.value)}
              className="w-full bg-surface rounded-lg p-3 text-white border border-surfaceTertiary"
              rows={3}
              placeholder="Дополнительная информация"
            />
          </div>

          <button
            type="submit"
            className="w-full py-3 bg-success text-white rounded-xl font-medium"
          >
            Оформить продажу
          </button>
        </form>
      )}

      <div className="mt-6 text-center text-textTertiary text-sm">
        История продаж будет доступна в аналитике
      </div>
    </div>
  )
}

