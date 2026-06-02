# Управление логистикой и парком автотранспорта

Полнофункциональное веб-приложение для управления парком большегрузного автотранспорта, заказами, водителями и трейлерами.

## 🎯 Технологический стек

**Backend:**
- Python 3.10+
- FastAPI (REST API)
- SQLAlchemy (ORM)
- PostgreSQL (база данных)
- JWT (аутентификация)
- Pydantic v2 (валидация)

**Frontend:**
- React 18
- Vite
- React Router (маршрутизация)
- Axios (HTTP запросы)

## 📁 Структура проекта

```
project/
├── backend/
│   ├── main.py              # FastAPI приложение со всеми маршрутами
│   ├── models.py            # SQLAlchemy модели
│   ├── schemas.py           # Pydantic схемы валидации
│   ├── database.py          # Конфиг БД PostgreSQL
│   ├── auth.py              # JWT и авторизация
│   ├── requirements.txt      # Python зависимости
│   └── .env                 # Переменные окружения
│
└── frontend/
    ├── src/
    │   ├── components/       # React компоненты
    │   ├── pages/           # Страницы приложения
    │   ├── App.jsx          # Главный компонент
    │   ├── main.jsx         # Точка входа
    │   └── index.css        # Глобальные стили
    ├── index.html           # HTML шаблон
    ├── package.json         # NPM зависимости
    └── vite.config.js       # Конфиг Vite
```

## 📊 Схема БД

### Таблицы

**Users** - Пользователи системы
- ID, username, email, hashed_password, role, is_active, created_at

**Trailers** - Трейлеры (прицепы)
- ID, brand, company, license_plate, capacity_kg, fuel_consumption_per_100km, trailer_length_m, cost_per_km, is_active

**Drivers** - Водители
- ID, full_name, passport_number, experience_years, class_level, auto_base, assigned_trailer_id, partner_driver_id, is_active

**Orders** - Заказы (рейсы)
- ID, title, pickup_location, delivery_location, distance_km, weight_kg, quantity, trailer_id, driver_id, created_by_id, status, created_at, updated_at

## 🚀 Установка и запуск

### Backend

1. **Установить зависимости:**
```bash
cd backend
pip install -r requirements.txt
```

2. **Настроить переменные окружения:**
Создать `.env` файл (шаблон уже есть)

3. **Создать БД PostgreSQL:**
```bash
createdb logistics_db
```

4. **Запустить приложение:**
```bash
python main.py
```
или
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend будет доступен на `http://localhost:8000`
API документация: `http://localhost:8000/docs`

### Frontend

1. **Установить зависимости:**
```bash
cd frontend
npm install
```

2. **Запустить dev сервер:**
```bash
npm run dev
```

Frontend будет доступен на `http://localhost:5173`

## 📝 API Эндпоинты

### Аутентификация
- `POST /api/auth/register` - Регистрация
- `POST /api/auth/login` - Вход
- `GET /api/auth/me` - Получить текущего пользователя

### Трейлеры
- `GET /api/trailers` - Список трейлеров
- `POST /api/trailers` - Создать трейлер
- `GET /api/trailers/{id}` - Получить трейлер
- `PUT /api/trailers/{id}` - Обновить трейлер
- `DELETE /api/trailers/{id}` - Удалить трейлер

### Водители
- `GET /api/drivers` - Список водителей
- `POST /api/drivers` - Создать водителя
- `GET /api/drivers/{id}` - Получить водителя
- `PUT /api/drivers/{id}` - Обновить водителя
- `DELETE /api/drivers/{id}` - Удалить водителя

### Заказы
- `GET /api/orders` - Список заказов (с сортировкой по distance/weight)
- `POST /api/orders` - Создать заказ
- `GET /api/orders/{id}` - Получить заказ
- `PUT /api/orders/{id}` - Обновить заказ
- `DELETE /api/orders/{id}` - Удалить заказ

### Аналитика
- `GET /api/analytics/top-trailer` - Лучший трейлер (по кол-во завершенных рейсов)
- `GET /api/analytics/top-driver` - Лучший водитель (по кол-во завершенных рейсов)
- `GET /api/analytics/solo-trips` - Рейсы без напарника (< 500 км)
- `GET /api/analytics/profit` - Общая прибыль предприятия
- `GET /api/analytics/dashboard` - Полная статистика для панели

## 🖥️ Интерфейс Frontend

### Страницы

1. **Авторизация** (`/login`)
   - Вход и регистрация
   - JWT токены
   - Демо учетные данные

2. **Панель управления** (`/`)
   - Статистика (лучший водитель, трейлер)
   - Общая прибыль
   - Кол-во рейсов без напарника

3. **Управление заказами** (`/orders`)
   - Таблица всех заказов
   - Сортировка по расстоянию и весу
   - Создание новых заказов
   - Удаление и редактирование статуса

4. **Отчеты** (`/reports`)
   - Список рейсов без напарника
   - Аналитическая информация

## 🧪 Тестирование

### Демо учетные данные
```
Логин: admin
Пароль: password123
```

### Создание тестовых данных

Для полного функционирования приложения нужно создать:
1. Трейлеры (через API `/api/trailers`)
2. Водителей (через API `/api/drivers`)
3. Заказы (через UI или API `/api/orders`)

## 📦 Производство

### Backend
```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend
```bash
npm install
npm run build
```

## 🔐 Безопасность

- Пароли хэшируются с bcrypt
- JWT токены для аутентификации
- CORS правильно настроен
- Валидация Pydantic для всех входных данных
- Ролевая модель доступа (admin, manager, driver)

## 📝 Примечания

- Для локальной разработки используется SQLite или PostgreSQL
- API автоматически генерирует OpenAPI документацию на `/docs`
- Все даты в формате ISO 8601
- Все цены в рублях (₽)

## 🐛 Возможные проблемы

### PostgreSQL не подключается
Убедитесь, что PostgreSQL запущена и DATABASE_URL в `.env` правильный

### CORS ошибки
Проверьте что frontend вызывает API правильно (через proxy в vite.config.js)

### Токен истекает
Обновите значение ACCESS_TOKEN_EXPIRE_MINUTES в `.env`

## 📞 Поддержка

Для разработки и тестирования используйте:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

**Версия:** 1.0.0
**Автор:** Full-Stack разработчик
**Дата:** 2026
