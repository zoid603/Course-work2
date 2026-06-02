from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Boolean, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from database import Base


class UserRole(str, enum.Enum):
    """Роли пользователей"""
    ADMIN = "admin"
    MANAGER = "manager"
    DRIVER = "driver"


class User(Base):
    """Модель пользователя"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(Enum(UserRole), default=UserRole.MANAGER)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Связи
    orders = relationship("Order", back_populates="created_by_user")


class Trailer(Base):
    """Модель трейлера (прицепа)"""
    __tablename__ = "trailers"

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String, index=True)  # Марка
    company = Column(String)  # Фирма
    license_plate = Column(String, unique=True, index=True)  # Гос. номер
    capacity_kg = Column(Float)  # Грузоподъемность (кг)
    fuel_consumption_per_100km = Column(Float)  # Расход топлива на 100 км
    trailer_length_m = Column(Float)  # Длина прицепа (м)
    cost_per_km = Column(Float)  # Стоимость перевозки (руб/км)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Связи
    orders = relationship("Order", back_populates="trailer")
    drivers = relationship("Driver", back_populates="assigned_trailer")


class Driver(Base):
    """Модель водителя"""
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)  # ФИО
    passport_number = Column(String, unique=True, index=True)  # Номер паспорта
    experience_years = Column(Integer)  # Стаж работы (лет)
    class_level = Column(String)  # Классность (например, A, B, C)
    auto_base = Column(String)  # Автобаза
    assigned_trailer_id = Column(Integer, ForeignKey("trailers.id"), nullable=True)
    partner_driver_id = Column(Integer, ForeignKey("drivers.id"), nullable=True)  # Напарник
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Связи
    assigned_trailer = relationship("Trailer", back_populates="drivers", foreign_keys=[assigned_trailer_id])
    orders = relationship("Order", back_populates="driver")
    partner_driver = relationship("Driver", remote_side=[id], foreign_keys=[partner_driver_id])


class Order(Base):
    """Модель заказа (рейса)"""
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)  # Название/описание заказа
    pickup_location = Column(String)  # Пункт отправления
    delivery_location = Column(String)  # Пункт назначения
    distance_km = Column(Float)  # Расстояние в км
    weight_kg = Column(Float)  # Вес груза (кг)
    quantity = Column(Integer)  # Количество мест
    trailer_id = Column(Integer, ForeignKey("trailers.id"))
    driver_id = Column(Integer, ForeignKey("drivers.id"))
    created_by_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="pending")  # pending, in_progress, completed, cancelled
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Связи
    trailer = relationship("Trailer", back_populates="orders")
    driver = relationship("Driver", back_populates="orders")
    created_by_user = relationship("User", back_populates="orders")
