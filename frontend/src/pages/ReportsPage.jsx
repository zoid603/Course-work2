import { useState, useEffect } from 'react'
import './ReportsPage.css'

function ReportsPage() {
  const [soloTrips, setSoloTrips] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const fetchSoloTrips = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch('/api/analytics/solo-trips', {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        if (!response.ok) throw new Error('Failed to fetch solo trips')
        const data = await response.json()
        setSoloTrips(data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchSoloTrips()
  }, [])

  return (
    <div className="reports-container">
      <div className="container">
        <h1>📈 Отчеты и аналитика</h1>

        <div className="card">
          <h2>Рейсы без напарника (расстояние менее 500 км)</h2>
          
          {loading && <p>Загрузка данных...</p>}
          {error && <div className="alert alert-error">Ошибка: {error}</div>}

          {soloTrips.length === 0 && !loading && (
            <p className="no-data">Нет рейсов без напарника</p>
          )}

          {soloTrips.length > 0 && (
            <div className="table-responsive">
              <table className="table">
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Название</th>
                    <th>Водитель</th>
                    <th>Откуда</th>
                    <th>Куда</th>
                    <th>Расстояние (км)</th>
                  </tr>
                </thead>
                <tbody>
                  {soloTrips.map(trip => (
                    <tr key={trip.id}>
                      <td>{trip.id}</td>
                      <td>{trip.title}</td>
                      <td>{trip.driver_full_name}</td>
                      <td>{trip.pickup_location}</td>
                      <td>{trip.delivery_location}</td>
                      <td>{trip.distance_km}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>

        <div className="reports-info">
          <h3>ℹ️ Информация об отчетах</h3>
          <ul>
            <li>На панели управления отображается полная статистика</li>
            <li>Лучший трейлер - с наибольшим количеством завершенных рейсов</li>
            <li>Лучший водитель - с наибольшим количеством завершенных рейсов</li>
            <li>Общая прибыль рассчитывается как: расстояние × стоимость перевозки (руб/км)</li>
            <li>Рейсы без напарника - заказы, где у водителя нет напарника и расстояние менее 500 км</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default ReportsPage
