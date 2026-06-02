import { useState, useEffect } from 'react'
import OrderForm from '../components/OrderForm'
import './OrdersPage.css'

function OrdersPage() {
  const [orders, setOrders] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [sortBy, setSortBy] = useState('created_at')
  const [sortOrder, setSortOrder] = useState('desc')
  const [formLoading, setFormLoading] = useState(false)

  const fetchOrders = async () => {
    try {
      const token = localStorage.getItem('token')
      const params = new URLSearchParams({
        sort_by: sortBy === 'created_at' ? '' : sortBy,
        order: sortOrder,
        limit: 50
      })
      const response = await fetch(`/api/orders?${params}`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })
      if (!response.ok) throw new Error('Failed to fetch orders')
      const data = await response.json()
      setOrders(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchOrders()
  }, [sortBy, sortOrder])

  const handleCreateOrder = async (formData) => {
    setFormLoading(true)
    try {
      const token = localStorage.getItem('token')
      const response = await fetch('/api/orders', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify(formData)
      })
      if (!response.ok) throw new Error('Failed to create order')
      const newOrder = await response.json()
      setOrders([newOrder, ...orders])
      alert('Заказ успешно создан!')
    } catch (err) {
      alert(`Ошибка: ${err.message}`)
    } finally {
      setFormLoading(false)
    }
  }

  const handleDeleteOrder = async (orderId) => {
    if (!window.confirm('Вы уверены, что хотите удалить этот заказ?')) return

    try {
      const token = localStorage.getItem('token')
      const response = await fetch(`/api/orders/${orderId}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })
      if (!response.ok) throw new Error('Failed to delete order')
      setOrders(orders.filter(o => o.id !== orderId))
      alert('Заказ успешно удален!')
    } catch (err) {
      alert(`Ошибка: ${err.message}`)
    }
  }

  const handleUpdateStatus = async (orderId, newStatus) => {
    try {
      const token = localStorage.getItem('token')
      const response = await fetch(`/api/orders/${orderId}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ status: newStatus })
      })
      if (!response.ok) throw new Error('Failed to update order')
      fetchOrders()
      alert('Статус обновлен!')
    } catch (err) {
      alert(`Ошибка: ${err.message}`)
    }
  }

  return (
    <div className="orders-container">
      <div className="container">
        <h1>📦 Управление заказами</h1>

        <OrderForm onSubmit={handleCreateOrder} loading={formLoading} />

        <div className="card">
          <h2>Список заказов</h2>

          <div className="sort-controls">
            <select value={sortBy} onChange={(e) => setSortBy(e.target.value)}>
              <option value="created_at">По дате создания</option>
              <option value="distance">По расстоянию</option>
              <option value="weight">По весу</option>
            </select>
            <select value={sortOrder} onChange={(e) => setSortOrder(e.target.value)}>
              <option value="asc">По возрастанию</option>
              <option value="desc">По убыванию</option>
            </select>
          </div>

          {loading && <p>Загрузка заказов...</p>}
          {error && <div className="alert alert-error">Ошибка: {error}</div>}

          {orders.length === 0 && !loading && (
            <p className="no-data">Нет заказов</p>
          )}

          {orders.length > 0 && (
            <div className="table-responsive">
              <table className="table">
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Название</th>
                    <th>Откуда → Куда</th>
                    <th>Расстояние (км)</th>
                    <th>Вес (кг)</th>
                    <th>Водитель</th>
                    <th>Трейлер</th>
                    <th>Статус</th>
                    <th>Действия</th>
                  </tr>
                </thead>
                <tbody>
                  {orders.map(order => (
                    <tr key={order.id}>
                      <td>{order.id}</td>
                      <td>{order.title}</td>
                      <td>{order.pickup_location} → {order.delivery_location}</td>
                      <td>{order.distance_km}</td>
                      <td>{order.weight_kg}</td>
                      <td>{order.driver?.full_name || 'N/A'}</td>
                      <td>{order.trailer?.brand || 'N/A'}</td>
                      <td>
                        <select
                          value={order.status}
                          onChange={(e) => handleUpdateStatus(order.id, e.target.value)}
                          className="status-select"
                        >
                          <option value="pending">Ожидание</option>
                          <option value="in_progress">В процессе</option>
                          <option value="completed">Завершено</option>
                          <option value="cancelled">Отменено</option>
                        </select>
                      </td>
                      <td>
                        <button
                          onClick={() => handleDeleteOrder(order.id)}
                          className="button button-danger"
                          style={{ padding: '5px 10px', fontSize: '12px' }}
                        >
                          Удалить
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default OrdersPage
