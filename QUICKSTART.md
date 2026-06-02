# Быстрое начало

## Для Windows

### 1. Backend

```powershell
# Перейти в папку backend
cd backend

# Создать виртуальное окружение
python -m venv venv

# Активировать окружение
.\venv\Scripts\Activate.ps1

# Установить зависимости
pip install -r requirements.txt

# Запустить сервер
python main.py
```

Backend будет доступен на: `http://localhost:8000`

### 2. Frontend

```powershell
# В новом терминале, перейти в папку frontend
cd frontend

# Установить зависимости
npm install

# Запустить dev сервер
npm run dev
```

Frontend будет доступен на: `http://localhost:5173`

---

## Для Linux/Mac

### 1. Backend

```bash
# Перейти в папку backend
cd backend

# Создать виртуальное окружение
python3 -m venv venv

# Активировать окружение
source venv/bin/activate

# Установить зависимости
pip install -r requirements.txt

# Запустить сервер
python main.py
```

### 2. Frontend

```bash
# В новом терминале
cd frontend

# Установить зависимости
npm install

# Запустить dev сервер
npm run dev
```

---

## Подготовка БД PostgreSQL

### На Windows

```powershell
# Установить PostgreSQL если нет
# https://www.postgresql.org/download/windows/

# Запустить PostgreSQL (pgAdmin 4)
# или из cmd/PowerShell если PostgreSQL в PATH

# Создать БД
psql -U postgres -c "CREATE DATABASE logistics_db;"
```

### На Linux

```bash
# Установить PostgreSQL
sudo apt-get install postgresql postgresql-contrib

# Запустить сервис
sudo service postgresql start

# Создать БД
sudo -u postgres psql -c "CREATE DATABASE logistics_db;"
```

### На Mac

```bash
# Установить PostgreSQL через Homebrew
brew install postgresql
brew services start postgresql

# Создать БД
psql postgres -c "CREATE DATABASE logistics_db;"
```

---

## Первые шаги

1. Откройте браузер на `http://localhost:5173`
2. Зарегистрируйтесь или используйте демо учетные данные:
   - Логин: `admin`
   - Пароль: `password123`

3. Создайте трейлеры:
   - Нужно создать хотя бы один трейлер перед добавлением заказов
   - Пример: Toyota, лицензия АВ-12345, 5000 кг, 3 руб/км

4. Создайте водителей:
   - Пример: Иван Иванов, паспорт 1234 567890, опыт 5 лет, класс B

5. Создайте заказы:
   - На странице "Заказы" кликните "Создать заказ"
   - Выберите трейлер, водителя и введите маршрут

6. Просмотрите статистику:
   - На главной странице видна полная информация

---

## Обычные команды

### Backend

```bash
# Запуск с автоперезагрузкой
uvicorn main:app --reload --port 8000

# Запуск на всех интерфейсах
uvicorn main:app --host 0.0.0.0 --port 8000

# Просмотр Swagger документации
# http://localhost:8000/docs
```

### Frontend

```bash
# Рабочий режим
npm run dev

# Или запустить на другом порте
npm run dev -- --port 5174

# Сборка для продакшена
npm run build

# Просмотр собранного сайта
npm run preview
```

---

## Поиск и устранение ошибок

### FastAPI не запускается
- Убедитесь, что port 8000 свободен
- Проверьте Python версия (должна быть ≥ 3.10)

### PostgreSQL подключение失败
- Проверьте `.env` файл
- Убедитесь что PostgreSQL запущена
- Создайте БД если не создана

### Frontend не подключается к API
- Проверьте proxy в `vite.config.js`
- Убедитесь что backend запущен
- Смотрите консоль браузера (F12) для ошибок CORS

### CORS ошибки
- Backend автоматически позволяет запросы с localhost
- Если нужно, отредактируйте CORS_ORIGINS в `main.py`
