from datetime import datetime
from typing import Optional

from sqlmodel import SQLModel, Field


class ProductoCategoria(SQLModel, table=True):
    __tablename__ = "producto_categoria"

    producto_id: Optional[int] = Field(primary_key=True)
    categoria_id: Optional[int] = Field(primary_key=True)

    es_principal: bool = Field(default=False, nullable=False)

    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)