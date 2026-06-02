import { Link, useNavigate } from 'react-router-dom'
import './Navigation.css'

function Navigation({ user, onLogout }) {
  const navigate = useNavigate()

  const handleLogout = () => {
    onLogout()
    navigate('/login')
  }

  return (
    <nav className="navbar">
      <div className="nav-container">
        <Link to="/" className="nav-logo">
          Логистика 🚛
        </Link>
        <ul className="nav-menu">
          <li className="nav-item">
            <Link to="/" className="nav-link">Панель управления</Link>
          </li>
          <li className="nav-item">
            <Link to="/orders" className="nav-link">Заказы</Link>
          </li>
          <li className="nav-item">
            <Link to="/reports" className="nav-link">Отчеты</Link>
          </li>
        </ul>
        <div className="nav-user">
          <span className="user-info">{user?.username} ({user?.role})</span>
          <button onClick={handleLogout} className="button button-danger">
            Выход
          </button>
        </div>
      </div>
    </nav>
  )
}

export default Navigation
