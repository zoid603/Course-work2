"""
Скрипт для инициализации БД с демо данными
Запустить: python init_db.py
"""

from database import engine, SessionLocal, Base
import models
from auth import get_password_hash
from datetime import datetime

def init_db():
    """Создать таблицы и заполнить демо данными"""
    
    # Создать все таблицы
    Base.metadata.create_all(bind=engine)
    print("✓ Таблицы созданы")
    
    db = SessionLocal()
    
    try:
        # Проверить, есть ли уже данные
        if db.query(models.User).first():
            print("✓ База данных уже инициализирована")
            return
        
        # Создать администратора
        admin_user = models.User(
            username="admin",
            email="admin@logistics.local",
            hashed_password=get_password_hash("password123"),
            role=models.UserRole.ADMIN
        )
        db.add(admin_user)
        db.commit()
        print("✓ Администратор создан (admin / password123)")
        
        # Создать менеджера
        manager_user = models.User(
            username="manager",
            email="manager@logistics.local",
            hashed_password=get_password_hash("password123"),
            role=models.UserRole.MANAGER
        )
        db.add(manager_user)
        db.commit()
        print("✓ Менеджер создан (manager / password123)")
        
        # Создать несколько трейлеров
        trailers = [
            models.Trailer(
                brand="Volvo",
                company="TransLogistics",
                license_plate="АВ-1234-БВ",
                capacity_kg=20000,
                fuel_consumption_per_100km=35,
                trailer_length_m=13.6,
                cost_per_km=75.50
            ),
            models.Trailer(
                brand="Scania",
                company="FastTransit",
                license_plate="СД-5678-ГД",
                capacity_kg=25000,
                fuel_consumption_per_100km=32,
                trailer_length_m=14.5,
                cost_per_km=82.00
            ),
            models.Trailer(
                brand="MAN",
                company="CargoExpress",
                license_plate="ЕФ-9012-ЖЧ",
                capacity_kg=19000,
                fuel_consumption_per_100km=38,
                trailer_length_m=13.0,
                cost_per_km=70.00
            )
        ]
        db.add_all(trailers)
        db.commit()
        print(f"✓ {len(trailers)} трейлеров создано")
        
        # Создать водителей
        drivers = [
            models.Driver(
                full_name="Иван Иванов",
                passport_number="1234567890",
                experience_years=7,
                class_level="C+E",
                auto_base="Москва",
                assigned_trailer_id=trailers[0].id
            ),
            models.Driver(
                full_name="Петр Петров",
                passport_number="0987654321",
                experience_years=5,
                class_level="C+E",
                auto_base="Москва",
                assigned_trailer_id=trailers[1].id,
                partner_driver_id=1  # Иван его напарник
            ),
            models.Driver(
                full_name="Сергей Сергеев",
                passport_number="1122334455",
                experience_years=10,
                class_level="C+E",
                auto_base="СПб",
                assigned_trailer_id=trailers[2].id
            )
        ]
        db.add_all(drivers)
        db.commit()
        print(f"✓ {len(drivers)} водителей создано")
        
        # Создать несколько заказов
        orders = [
            models.Order(
                title="Доставка мебели из Москвы в Тулу",
                pickup_location="Москва",
                delivery_location="Тула",
                distance_km=180,
                weight_kg=15000,
                quantity=45,
                trailer_id=trailers[0].id,
                driver_id=drivers[0].id,
                created_by_id=admin_user.id,
                status="completed"
            ),
            models.Order(
                title="Транспортировка электроники в СПб",
                pickup_location="Москва",
                delivery_location="Санкт-Петербург",
                distance_km=700,
                weight_kg=12000,
                quantity=30,
                trailer_id=trailers[1].id,
                driver_id=drivers[1].id,
                created_by_id=admin_user.id,
                status="completed"
            ),
            models.Order(
                title="Доставка продуктов в Казань",
                pickup_location="Москва",
                delivery_location="Казань",
                distance_km=400,
                weight_kg=18000,
                quantity=50,
                trailer_id=trailers[2].id,
                driver_id=drivers[2].id,
                created_by_id=admin_user.id,
                status="in_progress"
            )
        ]
        db.add_all(orders)
        db.commit()
        print(f"✓ {len(orders)} заказов создано")
        
        print("\n✓ База данных успешно инициализирована!")
        print("\nДемо учетные данные:")
        print("  Логин: admin, Пароль: password123")
        print("  Логин: manager, Пароль: password123")
        
    except Exception as e:
        print(f"✗ Ошибка: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
