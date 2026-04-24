from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel


class ProductoCreate(SQLModel):
    nombre: str
    descripcion: Optional[str] = None
    precio_base: float
    imagenes_url: list[str] = []
    stock_cantidad: int = 0
    disponible: bool = True


class ProductoUpdate(SQLModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio_base: Optional[float] = None
    imagenes_url: Optional[list[str]] = None
    stock_cantidad: Optional[int] = None
    disponible: Optional[bool] = None


class ProductoRead(SQLModel):
    id: int
    nombre: str
    descripcion: Optional[str]
    precio_base: float
    imagenes_url: list[str]
    stock_cantidad: int
    disponible: bool
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]