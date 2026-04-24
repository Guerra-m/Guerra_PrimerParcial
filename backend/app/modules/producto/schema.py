from datetime import datetime
from decimal import Decimal

from pydantic import Field
from sqlmodel import SQLModel


class ProductoCreate(SQLModel):
    nombre: str
    descripcion: str | None = None
    precio_base: Decimal
    imagenes_url: list[str] = Field(default_factory=list)
    stock_cantidad: int = 0
    disponible: bool = True


class ProductoUpdate(SQLModel):
    nombre: str | None = None
    descripcion: str | None = None
    precio_base: Decimal | None = None
    imagenes_url: list[str] | None = None
    stock_cantidad: int | None = None
    disponible: bool | None = None


class ProductoRead(SQLModel):
    id: int
    nombre: str
    descripcion: str | None
    precio_base: Decimal
    imagenes_url: list[str]
    stock_cantidad: int
    disponible: bool
    created_at: datetime | None
    updated_at: datetime | None
    deleted_at: datetime | None
