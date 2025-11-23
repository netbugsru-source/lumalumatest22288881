import { useEffect, useState } from 'react'
import { useAuth } from '../hooks/useAuth'
import apiClient from '../api/client'

interface Material {
  id: number
  name: string
  unit: string
  current_quantity: number
  min_quantity: number
}

export default function MaterialsPage() {
  const { user } = useAuth()
  const [materials, setMaterials] = useState<Material[]>([])
  const [loading, setLoading] = useState(true)
  const [showAddForm, setShowAddForm] = useState(false)
  const [selectedMaterial, setSelectedMaterial] = useState<number | null>(null)
  const [quantity, setQuantity] = useState('')
  const [price, setPrice] = useState('')

  useEffect(() => {
    loadMaterials()
  }, [])

  const loadMaterials = async () => {
    try {
      setLoading(true)
      const response = await apiClient.get('/api/materials')
      setMaterials(response.data.materials || [])
    } catch (error) {
      console.error('Error loading materials:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleAddMaterial = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!selectedMaterial || !quantity || !price) {
      alert('Заполните все поля')
      return
    }

    try {
      await apiClient.post('/api/materials/add', {
        material_id: selectedMaterial,
        quantity: parseFloat(quantity),
        price_per_unit: parseFloat(price),
      })
      setShowAddForm(false)
      setQuantity('')
      setPrice('')
      setSelectedMaterial(null)
      loadMaterials()
    } catch (error) {
      console.error('Error adding material:', error)
      alert('Ошибка при добавлении материала')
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
      <h1 className="text-2xl font-bold mb-4">Материалы</h1>

      {/* Список материалов */}
      <div className="space-y-3 mb-4">
        {materials.length === 0 ? (
          <div className="text-center text-textTertiary py-8">
            Нет материалов
          </div>
        ) : (
          materials.map((material) => {
            const isLow = material.current_quantity <= material.min_quantity
            return (
              <div
                key={material.id}
                className={`bg-surfaceSecondary rounded-xl p-4 border ${
                  isLow ? 'border-danger' : 'border-surfaceTertiary'
                }`}
              >
                <div className="flex justify-between items-start">
                  <div className="flex-1">
                    <h3 className="font-semibold text-lg mb-1">
                      {material.name}
                    </h3>
                    <div className="flex items-center gap-4 text-sm">
                      <span className="text-textSecondary">
                        Остаток: {material.current_quantity} {material.unit}
                      </span>
                      {isLow && (
                        <span className="text-danger font-medium">
                          ⚠ Низкий остаток
                        </span>
                      )}
                    </div>
                    {material.min_quantity > 0 && (
                      <div className="text-textTertiary text-xs mt-1">
                        Мин: {material.min_quantity} {material.unit}
                      </div>
                    )}
                  </div>
                </div>
              </div>
            )
          })
        )}
      </div>

      {/* Кнопка добавления прихода */}
      {(user?.role === 'admin' ||
        user?.role === 'manager' ||
        user?.role === 'master' ||
        user?.role === 'storekeeper') && (
        <>
          <button
            onClick={() => setShowAddForm(!showAddForm)}
            className="w-full py-3 bg-accent text-white rounded-xl font-medium mb-4"
          >
            {showAddForm ? 'Отмена' : 'Добавить приход материала'}
          </button>

          {showAddForm && (
            <form onSubmit={handleAddMaterial} className="bg-surfaceSecondary rounded-xl p-4">
              <h3 className="font-semibold mb-4">Новый приход</h3>

              <div className="mb-4">
                <label className="block text-sm text-textSecondary mb-2">
                  Материал
                </label>
                <select
                  value={selectedMaterial || ''}
                  onChange={(e) => setSelectedMaterial(parseInt(e.target.value))}
                  className="w-full bg-surface rounded-lg p-3 text-white border border-surfaceTertiary"
                >
                  <option value="">Выберите материал</option>
                  {materials.map((mat) => (
                    <option key={mat.id} value={mat.id}>
                      {mat.name} ({mat.unit})
                    </option>
                  ))}
                </select>
              </div>

              <div className="mb-4">
                <label className="block text-sm text-textSecondary mb-2">
                  Количество
                </label>
                <input
                  type="number"
                  step="0.01"
                  value={quantity}
                  onChange={(e) => setQuantity(e.target.value)}
                  className="w-full bg-surface rounded-lg p-3 text-white border border-surfaceTertiary"
                  placeholder="0.00"
                />
              </div>

              <div className="mb-4">
                <label className="block text-sm text-textSecondary mb-2">
                  Цена за единицу (₽)
                </label>
                <input
                  type="number"
                  step="0.01"
                  value={price}
                  onChange={(e) => setPrice(e.target.value)}
                  className="w-full bg-surface rounded-lg p-3 text-white border border-surfaceTertiary"
                  placeholder="0.00"
                />
              </div>

              <button
                type="submit"
                className="w-full py-3 bg-success text-white rounded-xl font-medium"
              >
                Добавить
              </button>
            </form>
          )}
        </>
      )}
    </div>
  )
}

