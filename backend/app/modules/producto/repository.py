from sqlmodel import Session, select
from sqlalchemy.orm import selectinload

from app.modules.producto.model import Producto
from app.modules.categoria.model import Categoria
from app.modules.ingrediente.model import Ingrediente


class ProductoRepository:

    def __init__(self, session: Session):
        self.session = session

    # -------------------------
    # QUERIES
    # -------------------------

    def get_all(self):
        statement = (
            select(Producto)
            .options(
                selectinload(Producto.categorias),
                selectinload(Producto.ingredientes)
            )
        )
        return self.session.exec(statement).all()

    def get_by_id(self, producto_id: int):
        statement = (
            select(Producto)
            .where(Producto.id == producto_id)
            .options(
                selectinload(Producto.categorias),
                selectinload(Producto.ingredientes)
            )
        )
        return self.session.exec(statement).first()

    def get_filtered(self, min_precio, max_precio, limit, offset):
        statement = (
            select(Producto)
            .options(
                selectinload(Producto.categorias),
                selectinload(Producto.ingredientes)
            )
            .where(
                Producto.precio_base >= min_precio,
                Producto.precio_base <= max_precio
            )
            .offset(offset)
            .limit(limit)
        )
        return self.session.exec(statement).all()

    # -------------------------
    # HELPERS
    # -------------------------

    def _get_categorias(self, categorias_ids: list[int]):
        if not categorias_ids:
            return []

        categorias = [
            self.session.get(Categoria, cid)
            for cid in categorias_ids
        ]
        return [c for c in categorias if c]

    def _get_ingredientes(self, ingredientes_ids: list[int]):
        if not ingredientes_ids:
            return []

        ingredientes = [
            self.session.get(Ingrediente, iid)
            for iid in ingredientes_ids
        ]
        return [i for i in ingredientes if i]

    # -------------------------
    # COMMANDS BASE
    # -------------------------

    def add(self, producto: Producto):
        self.session.add(producto)

    def delete(self, producto: Producto):
        self.session.delete(producto)

    # -------------------------
    # CREATE
    # -------------------------

    def create_with_relations(
        self,
        producto: Producto,
        categorias_ids: list[int],
        ingredientes_ids: list[int]
    ):
        producto.categorias = self._get_categorias(categorias_ids)
        producto.ingredientes = self._get_ingredientes(ingredientes_ids)

        self.session.add(producto)

        # 🔥 FIX CRÍTICO: asegura ID antes de responder
        self.session.flush()
        self.session.refresh(producto)

        return producto

    # -------------------------
    # UPDATE
    # -------------------------

    def update_with_relations(
        self,
        producto: Producto,
        data: dict
    ):
        categorias_ids = data.pop("categorias_ids", None)
        ingredientes_ids = data.pop("ingredientes_ids", None)

        # campos simples
        for key, value in data.items():
            setattr(producto, key, value)

        # relaciones
        if categorias_ids is not None:
            producto.categorias = self._get_categorias(categorias_ids)

        if ingredientes_ids is not None:
            producto.ingredientes = self._get_ingredientes(ingredientes_ids)

        self.session.add(producto)

        # 🔥 FIX CRÍTICO
        self.session.flush()
        self.session.refresh(producto)

        return producto