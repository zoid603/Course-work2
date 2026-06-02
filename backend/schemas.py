from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum


class UserRole(str, Enum):
    """Роли пользователей"""
    ADMIN = "admin"
    MANAGER = "manager"
    DRIVER = "driver"


# ==================== Trailer Schemas ====================
class TrailerBase(BaseModel):
    brand: str
    company: str
    license_plate: str
    capacity_kg: float
    fuel_consumption_per_100km: float
    trailer_length_m: float
    cost_per_km: float


class TrailerCreate(TrailerBase):
    pass


class TrailerUpdate(BaseModel):
    brand: Optional[str] = None
    company: Optional[str] = None
    capacity_kg: Optional[float] = None
    fuel_consumption_per_100km: Optional[float] = None
    trailer_length_m: Optional[float] = None
    cost_per_km: Optional[float] = None
    is_active: Optional[bool] = None


class TrailerResponse(TrailerBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ==================== Driver Schemas ====================
class DriverBase(BaseModel):
    full_name: str
    passport_number: str
    experience_years: int
    class_level: str
    auto_base: str


class DriverCreate(DriverBase):
    assigned_trailer_id: Optional[int] = None
    partner_driver_id: Optional[int] = None


class DriverUpdate(BaseModel):
    full_name: Optional[str] = None
    experience_years: Optional[int] = None
    class_level: Optional[str] = None
    auto_base: Optional[str] = None
    assigned_trailer_id: Optional[int] = None
    partner_driver_id: Optional[int] = None
    is_active: Optional[bool] = None


class DriverResponse(DriverBase):
    id: int
    assigned_trailer_id: Optional[int]
    partner_driver_id: Optional[int]
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ==================== Order Schemas ====================
class OrderBase(BaseModel):
    title: str
    pickup_location: str
    delivery_location: str
    distance_km: float
    weight_kg: float
    quantity: int


class OrderCreate(OrderBase):
    trailer_id: int
    driver_id: int


class OrderUpdate(BaseModel):
    title: Optional[str] = None
    pickup_location: Optional[str] = None
    delivery_location: Optional[str] = None
    distance_km: Optional[float] = None
    weight_kg: Optional[float] = None
    quantity: Optional[int] = None
    trailer_id: Optional[int] = None
    driver_id: Optional[int] = None
    status: Optional[str] = None


class OrderResponse(OrderBase):
    id: int
    trailer_id: int
    driver_id: int
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class OrderWithDetails(OrderResponse):
    """Заказ с полной информацией о трейлере и водителе"""
    trailer: TrailerResponse
    driver: DriverResponse


# ==================== User Schemas ====================
class UserBase(BaseModel):
    username: str
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    id: int
    role: UserRole
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class UserInDB(UserResponse):
    hashed_password: str


# ==================== Auth Schemas ====================
class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


class TokenData(BaseModel):
    username: Optional[str] = None


class LoginRequest(BaseModel):
    username: str
    password: str


# ==================== Statistics Schemas ====================
class TrailerStats(BaseModel):
    """Статистика по трейлеру"""
    id: int
    brand: str
    license_plate: str
    completed_orders_count: int


class DriverStats(BaseModel):
    """Статистика по водителю"""
    id: int
    full_name: str
    completed_orders_count: int


class SoloTripsResponse(BaseModel):
    """Рейс без напарника"""
    id: int
    title: str
    driver_full_name: str
    distance_km: float
    pickup_location: str
    delivery_location: str


class ProfitStats(BaseModel):
    """Статистика прибыли"""
    total_profit: float
    completed_orders_count: int
    average_profit_per_order: float


class DashboardStats(BaseModel):
    """Общая статистика для панели управления"""
    top_trailer: TrailerStats
    top_driver: DriverStats
    total_profit: ProfitStats
    solo_trips_count: int
