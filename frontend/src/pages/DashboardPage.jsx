import StatisticsBlock from '../components/StatisticsBlock'
import './DashboardPage.css'

function DashboardPage() {
  return (
    <div className="dashboard-container">
      <div className="container">
        <h1>📊 Панель управления</h1>
        <p className="dashboard-subtitle">Общая статистика и аналитика</p>
        <StatisticsBlock />
      </div>
    </div>
  )
}

export default DashboardPage
