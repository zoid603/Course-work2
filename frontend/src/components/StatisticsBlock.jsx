import { useState, useEffect } from 'react'
import './StatisticsBlock.css'

function StatisticsBlock() {
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch('/api/analytics/dashboard', {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        if (!response.ok) throw new Error('Failed to fetch statistics')
        const data = await response.json()
        setStats(data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchStats()
    const interval = setInterval(fetchStats, 30000) // Обновлять каждые 30 сек
    return () => clearInterval(interval)
  }, [])

  if (loading) return <div>Загрузка статистики...</div>
  if (error) return <div className="alert alert-error">Ошибка: {error}</div>

  return (
    <div className="stats-grid">
      <div className="stat-card">
        <div className="stat-label">Лучший трейлер</div>
        <div className="stat-value">{stats.top_trailer.brand}</div>
        <div className="stat-subtitle">
          Гос. номер: {stats.top_trailer.license_plate}
        </div>
        <div className="stat-subtitle">
          Выполнено рейсов: {stats.top_trailer.completed_orders_count}
        </div>
      </div>

      <div className="stat-card">
        <div className="stat-label">Лучший водитель</div>
        <div className="stat-value">{stats.top_driver.full_name}</div>
        <div className="stat-subtitle">
          Выполнено рейсов: {stats.top_driver.completed_orders_count}
        </div>
      </div>

      <div className="stat-card">
        <div className="stat-label">Общая прибыль</div>
        <div className="stat-value">
          {stats.total_profit.total_profit.toFixed(2)} ₽
        </div>
        <div className="stat-subtitle">
          Рейсов завершено: {stats.total_profit.completed_orders_count}
        </div>
        <div className="stat-subtitle">
          Средняя прибыль: {stats.total_profit.average_profit_per_order.toFixed(2)} ₽
        </div>
      </div>

      <div className="stat-card">
        <div className="stat-label">Рейсы без напарника</div>
        <div className="stat-value">{stats.solo_trips_count}</div>
        <div className="stat-subtitle">
          Расстояние &lt; 500 км
        </div>
      </div>
    </div>
  )
}

export default StatisticsBlock
