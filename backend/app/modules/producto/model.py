from datetime import datetime
from typing import Optional, List

from sqlmodel import SQLModel, Field
from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import JSON

class Producto(SQLModel, table=True):
    __tablename__ = "producto"

    id: Optional[int] = Field(default=None, primary_key=True)

    nombre: str = Field(max_length=150, nullable=False)
    descripcion: Optional[str] = None
    precio_base: float = Field(nullable=False, ge=0)

    imagenes_url: Optional[list[str]] = Field(default=None, sa_column=Column(JSON))

    stock_cantidad: int = Field(default=0, ge=0)
    disponible: bool = Field(default=True)

    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    deleted_at: Optional[datetime] = None