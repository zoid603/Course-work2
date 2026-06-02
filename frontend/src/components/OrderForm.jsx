import { useState, useEffect } from 'react'
import './OrderForm.css'

function OrderForm({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    title: '',
    pickup_location: '',
    delivery_location: '',
    distance_km: '',
    weight_kg: '',
    quantity: '',
    trailer_id: '',
    driver_id: ''
  })

  const [trailers, setTrailers] = useState([])
  const [drivers, setDrivers] = useState([])
  const [trailerLoading, setTrailerLoading] = useState(false)
  const [driverLoading, setDriverLoading] = useState(false)

  useEffect(() => {
    // Fetch trailers and drivers
    const token = localStorage.getItem('token')
    
    setTrailerLoading(true)
    fetch('/api/trailers', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
      .then(r => r.json())
      .then(data => setTrailers(data))
      .catch(() => setTrailers([]))
      .finally(() => setTrailerLoading(false))

    setDriverLoading(true)
    fetch('/api/drivers', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
      .then(r => r.json())
      .then(data => setDrivers(data))
      .catch(() => setDrivers([]))
      .finally(() => setDriverLoading(false))
  }, [])

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: name.includes('id') || name.includes('quantity') ? parseInt(value) || '' : value
    }))
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    onSubmit(formData)
    setFormData({
      title: '',
      pickup_location: '',
      delivery_location: '',
      distance_km: '',
      weight_kg: '',
      quantity: '',
      trailer_id: '',
      driver_id: ''
    })
  }

  return (
    <form onSubmit={handleSubmit} className="order-form">
      <h3>Создать новый заказ</h3>
      
      <div className="form-grid">
        <div className="form-group">
          <label htmlFor="title">Название/Описание:</label>
          <input
            type="text"
            id="title"
            name="title"
            value={formData.title}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="pickup_location">Пункт отправления:</label>
          <input
            type="text"
            id="pickup_location"
            name="pickup_location"
            value={formData.pickup_location}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="delivery_location">Пункт назначения:</label>
          <input
            type="text"
            id="delivery_location"
            name="delivery_location"
            value={formData.delivery_location}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="distance_km">Расстояние (км):</label>
          <input
            type="number"
            id="distance_km"
            name="distance_km"
            value={formData.distance_km}
            onChange={handleChange}
            required
            step="0.1"
          />
        </div>

        <div className="form-group">
          <label htmlFor="weight_kg">Вес груза (кг):</label>
          <input
            type="number"
            id="weight_kg"
            name="weight_kg"
            value={formData.weight_kg}
            onChange={handleChange}
            required
            step="0.1"
          />
        </div>

        <div className="form-group">
          <label htmlFor="quantity">Количество мест:</label>
          <input
            type="number"
            id="quantity"
            name="quantity"
            value={formData.quantity}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="trailer_id">Трейлер:</label>
          <select
            id="trailer_id"
            name="trailer_id"
            value={formData.trailer_id}
            onChange={handleChange}
            required
            disabled={trailerLoading}
          >
            <option value="">-- Выберите трейлер --</option>
            {trailers.map(t => (
              <option key={t.id} value={t.id}>
                {t.brand} ({t.license_plate})
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="driver_id">Водитель:</label>
          <select
            id="driver_id"
            name="driver_id"
            value={formData.driver_id}
            onChange={handleChange}
            required
            disabled={driverLoading}
          >
            <option value="">-- Выберите водителя --</option>
            {drivers.map(d => (
              <option key={d.id} value={d.id}>
                {d.full_name} ({d.class_level})
              </option>
            ))}
          </select>
        </div>
      </div>

      <button type="submit" disabled={loading} className="button button-success">
        {loading ? 'Создание...' : 'Создать заказ'}
      </button>
    </form>
  )
}

export default OrderForm
