from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import List, Optional
from sqlalchemy import func, and_

import models
import schemas
import auth
from database import engine, get_db, Base

# Создать таблицы если их нет
Base.metadata.create_all(bind=engine)

# Инициализировать FastAPI
app = FastAPI(
    title="Logistics Management API",
    description="API для управления логистикой и парком автотранспорта",
    version="1.0.0"
)

# Добавить CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== Authentication Endpoints ====================

@app.post("/api/auth/register", response_model=schemas.UserResponse)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """Регистрация нового пользователя"""
    # Проверить, существует ли пользователь
    db_user = db.query(models.User).filter(
        (models.User.username == user.username) | (models.User.email == user.email)
    ).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already registered"
        )
    
    # Создать пользователя
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        role=models.UserRole.MANAGER  # По умолчанию менеджер
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@app.post("/api/auth/login", response_model=schemas.Token)
def login(login_data: schemas.LoginRequest, db: Session = Depends(get_db)):
    """Вход пользователя"""
    user = auth.authenticate_user(db, login_data.username, login_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user
    }


@app.get("/api/auth/me", response_model=schemas.UserResponse)
def get_current_user_info(current_user = Depends(auth.get_current_active_user)):
    """Получить информацию о текущем пользователе"""
    return current_user


# ==================== Trailer Endpoints ====================

@app.post("/api/trailers", response_model=schemas.TrailerResponse)
def create_trailer(
    trailer: schemas.TrailerCreate,
    db: Session = Depends(get_db),
    current_user = Depends(auth.get_current_active_user)
):
    """Создать новый трейлер"""
    db_trailer = models.Trailer(**trailer.model_dump())
    db.add(db_trailer)
    db.commit()
    db.refresh(db_trailer)
    return db_trailer


@app.get("/api/trailers", response_model=List[schemas.TrailerResponse])
def get_trailers(
    db: Session = Depends(get_db),
    current_user = Depends(auth.get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    """Получить список трейлеров"""
    trailers = db.query(models.Trailer).offset(skip).limit(limit).all()
    return trailers


@app.get("/api/trailers/{trailer_id}", response_model=schemas.TrailerResponse)
def get_trailer(
    trailer_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(auth.get_current_active_user)
):
    """Получить трейлер по ID"""
    trailer = db.query(models.Trailer).filter(models.Trailer.id == trailer_id).first()
    if not trailer:
        raise HTTPException(status_code=404, detail="Trailer not found")
    return trailer


@app.put("/api/trailers/{trailer_id}", response_model=schemas.TrailerResponse)
def update_trailer(
    trailer_id: int,
    trailer_update: schemas.TrailerUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(auth.get_current_active_user)
):
    """Обновить трейлер"""
    db_trailer = db.query(models.Trailer).filter(models.Trailer.id == trailer_id).first()
    if not db_trailer:
        raise HTTPException(status_code=404, detail="Trailer not found")
    
    update_data = trailer_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_trailer, key, value)
    
    db.add(db_trailer)
    db.commit()
    db.refresh(db_trailer)
    return db_trailer


@app.delete("/api/trailers/{trailer_id}", status_code=204)
def delete_trailer(
    trailer_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(auth.get_current_active_user)
):
    """Удалить трейлер"""
    db_trailer = db.query(models.Trailer).filter(models.Trailer.id == trailer_id).first()
    if not db_trailer:
        raise HTTPException(status_code=404, detail="Trailer not found")
    
    db.delete(db_trailer)
    db.commit()
    return None


# ==================== Driver Endpoints ====================

@app.post("/api/drivers", response_model=schemas.DriverResponse)
def create_driver(
    driver: schemas.DriverCreate,
    db: Session = Depends(get_db),
    current_user = Depends(auth.get_current_active_user)
):
    """Создать нового водителя"""
    db_driver = models.Driver(**driver.model_dump())
    db.add(db_driver)
    db.commit()
    db.refresh(db_driver)
    return db_driver


@app.get("/api/drivers", response_model=List[schemas.DriverResponse])
def get_drivers(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    """Получить список водителей"""
    drivers = db.query(models.Driver).offset(skip).limit(limit).all()
    return drivers


@app.get("/api/drivers/{driver_id}", response_model=schemas.DriverResponse)
def get_driver(
    driver_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """Получить водителя по ID"""
    driver = db.query(models.Driver).filter(models.Driver.id == driver_id).first()
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    return driver


@app.put("/api/drivers/{driver_id}", response_model=schemas.DriverResponse)
def update_driver(
    driver_id: int,
    driver_update: schemas.DriverUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """Обновить водителя"""
    db_driver = db.query(models.Driver).filter(models.Driver.id == driver_id).first()
    if not db_driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    
    update_data = driver_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_driver, key, value)
    
    db.add(db_driver)
    db.commit()
    db.refresh(db_driver)
    return db_driver


@app.delete("/api/drivers/{driver_id}", status_code=204)
def delete_driver(
    driver_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """Удалить водителя"""
    db_driver = db.query(models.Driver).filter(models.Driver.id == driver_id).first()
    if not db_driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    
    db.delete(db_driver)
    db.commit()
    return None


# ==================== Order Endpoints ====================

@app.post("/api/orders", response_model=schemas.OrderResponse)
def create_order(
    order: schemas.OrderCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """Создать новый заказ"""
    # Проверить существование трейлера и водителя
    trailer = db.query(models.Trailer).filter(models.Trailer.id == order.trailer_id).first()
    if not trailer:
        raise HTTPException(status_code=404, detail="Trailer not found")
    
    driver = db.query(models.Driver).filter(models.Driver.id == order.driver_id).first()
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    
    db_order = models.Order(
        **order.model_dump(),
        created_by_id=current_user.id
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


@app.get("/api/orders", response_model=List[schemas.OrderWithDetails])
def get_orders(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    sort_by: Optional[str] = Query(None, description="Сортировка: 'distance' или 'weight'"),
    order: str = Query("asc", description="'asc' или 'desc'")
):
    """Получить список заказов с сортировкой"""
    query = db.query(models.Order)
    
    # Сортировка
    if sort_by == "distance":
        if order == "desc":
            query = query.order_by(models.Order.distance_km.desc())
        else:
            query = query.order_by(models.Order.distance_km.asc())
    elif sort_by == "weight":
        if order == "desc":
            query = query.order_by(models.Order.weight_kg.desc())
        else:
            query = query.order_by(models.Order.weight_kg.asc())
    else:
        query = query.order_by(models.Order.created_at.desc())
    
    orders = query.offset(skip).limit(limit).all()
    return orders


@app.get("/api/orders/{order_id}", response_model=schemas.OrderWithDetails)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """Получить заказ по ID"""
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.put("/api/orders/{order_id}", response_model=schemas.OrderResponse)
def update_order(
    order_id: int,
    order_update: schemas.OrderUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """Обновить заказ"""
    db_order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    update_data = order_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_order, key, value)
    
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


@app.delete("/api/orders/{order_id}", status_code=204)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """Удалить заказ"""
    db_order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    db.delete(db_order)
    db.commit()
    return None


# ==================== Analytics & Reports Endpoints ====================

@app.get("/api/analytics/top-trailer", response_model=schemas.TrailerStats)
def get_top_trailer(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """
    Определить трейлер с наибольшим выполненным количеством заказов
    """
    result = db.query(
        models.Trailer.id,
        models.Trailer.brand,
        models.Trailer.license_plate,
        func.count(models.Order.id).label("completed_orders_count")
    ).join(
        models.Order, models.Trailer.id == models.Order.trailer_id
    ).filter(
        models.Order.status == "completed"
    ).group_by(
        models.Trailer.id, models.Trailer.brand, models.Trailer.license_plate
    ).order_by(
        func.count(models.Order.id).desc()
    ).first()
    
    if not result:
        raise HTTPException(
            status_code=404,
            detail="No completed orders found"
        )
    
    return {
        "id": result[0],
        "brand": result[1],
        "license_plate": result[2],
        "completed_orders_count": result[3] or 0
    }


@app.get("/api/analytics/top-driver", response_model=schemas.DriverStats)
def get_top_driver(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """
    Определить водителя с наибольшим выполненным количеством заказов
    """
    result = db.query(
        models.Driver.id,
        models.Driver.full_name,
        func.count(models.Order.id).label("completed_orders_count")
    ).join(
        models.Order, models.Driver.id == models.Order.driver_id
    ).filter(
        models.Order.status == "completed"
    ).group_by(
        models.Driver.id, models.Driver.full_name
    ).order_by(
        func.count(models.Order.id).desc()
    ).first()
    
    if not result:
        raise HTTPException(
            status_code=404,
            detail="No completed orders found"
        )
    
    return {
        "id": result[0],
        "full_name": result[1],
        "completed_orders_count": result[2] or 0
    }


@app.get("/api/analytics/solo-trips", response_model=List[schemas.SoloTripsResponse])
def get_solo_trips(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """
    Получить список рейсов, выполняемых без напарника (расстояние менее 500 км)
    Условие: водитель без напарника (partner_driver_id IS NULL) и расстояние < 500 км
    """
    solo_trips = db.query(
        models.Order.id,
        models.Order.title,
        models.Driver.full_name,
        models.Order.distance_km,
        models.Order.pickup_location,
        models.Order.delivery_location
    ).join(
        models.Driver, models.Order.driver_id == models.Driver.id
    ).filter(
        and_(
            models.Driver.partner_driver_id.is_(None),
            models.Order.distance_km < 500
        )
    ).all()
    
    return [
        {
            "id": trip[0],
            "title": trip[1],
            "driver_full_name": trip[2],
            "distance_km": trip[3],
            "pickup_location": trip[4],
            "delivery_location": trip[5]
        }
        for trip in solo_trips
    ]


@app.get("/api/analytics/profit", response_model=schemas.ProfitStats)
def get_total_profit(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """
    Рассчитать общую прибыль предприятия
    Прибыль = расстояние * стоимость перевозки (руб/км) трейлера
    """
    completed_orders = db.query(
        models.Order.id,
        models.Order.distance_km,
        models.Trailer.cost_per_km
    ).join(
        models.Trailer, models.Order.trailer_id == models.Trailer.id
    ).filter(
        models.Order.status == "completed"
    ).all()
    
    if not completed_orders:
        return {
            "total_profit": 0.0,
            "completed_orders_count": 0,
            "average_profit_per_order": 0.0
        }
    
    total_profit = sum(order[1] * order[2] for order in completed_orders)
    count = len(completed_orders)
    
    return {
        "total_profit": total_profit,
        "completed_orders_count": count,
        "average_profit_per_order": total_profit / count if count > 0 else 0.0
    }


@app.get("/api/analytics/dashboard", response_model=schemas.DashboardStats)
def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    """
    Получить все статистики для панели управления
    """
    # Top trailer
    top_trailer_result = db.query(
        models.Trailer.id,
        models.Trailer.brand,
        models.Trailer.license_plate,
        func.count(models.Order.id).label("completed_orders_count")
    ).join(
        models.Order, models.Trailer.id == models.Order.trailer_id
    ).filter(
        models.Order.status == "completed"
    ).group_by(
        models.Trailer.id, models.Trailer.brand, models.Trailer.license_plate
    ).order_by(
        func.count(models.Order.id).desc()
    ).first()
    
    # Top driver
    top_driver_result = db.query(
        models.Driver.id,
        models.Driver.full_name,
        func.count(models.Order.id).label("completed_orders_count")
    ).join(
        models.Order, models.Driver.id == models.Order.driver_id
    ).filter(
        models.Order.status == "completed"
    ).group_by(
        models.Driver.id, models.Driver.full_name
    ).order_by(
        func.count(models.Order.id).desc()
    ).first()
    
    # Total profit
    completed_orders = db.query(
        models.Order.distance_km,
        models.Trailer.cost_per_km
    ).join(
        models.Trailer, models.Order.trailer_id == models.Trailer.id
    ).filter(
        models.Order.status == "completed"
    ).all()
    
    total_profit = sum(order[0] * order[1] for order in completed_orders)
    profit_count = len(completed_orders)
    
    # Solo trips count
    solo_trips_count = db.query(models.Order).join(
        models.Driver, models.Order.driver_id == models.Driver.id
    ).filter(
        and_(
            models.Driver.partner_driver_id.is_(None),
            models.Order.distance_km < 500
        )
    ).count()
    
    return {
        "top_trailer": {
            "id": top_trailer_result[0] if top_trailer_result else 0,
            "brand": top_trailer_result[1] if top_trailer_result else "N/A",
            "license_plate": top_trailer_result[2] if top_trailer_result else "N/A",
            "completed_orders_count": top_trailer_result[3] if top_trailer_result else 0
        },
        "top_driver": {
            "id": top_driver_result[0] if top_driver_result else 0,
            "full_name": top_driver_result[1] if top_driver_result else "N/A",
            "completed_orders_count": top_driver_result[2] if top_driver_result else 0
        },
        "total_profit": {
            "total_profit": total_profit,
            "completed_orders_count": profit_count,
            "average_profit_per_order": total_profit / profit_count if profit_count > 0 else 0.0
        },
        "solo_trips_count": solo_trips_count
    }


# ==================== Health Check ====================

@app.get("/health")
def health_check():
    """Проверка здоровья приложения"""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
