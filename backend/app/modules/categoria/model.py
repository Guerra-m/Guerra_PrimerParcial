from datetime import datetime
from typing import Optional

from sqlmodel import SQLModel, Field


class Categoria(SQLModel, table=True):
    __tablename__ = "categoria"

    id: Optional[int] = Field(default=None, primary_key=True)

    parent_id: Optional[int] = Field(default=None)

    nombre: str = Field(max_length=100, nullable=False, unique=True)
    descripcion: Optional[str] = None
    imagen_url: Optional[str] = None

    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    deleted_at: Optional[datetime] = None