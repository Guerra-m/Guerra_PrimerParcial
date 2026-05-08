from sqlmodel import select
from sqlalchemy.orm import selectinload

from app.modules.producto.model import Producto
from app.modules.categoria.model import Categoria
from app.modules.ingrediente.model import Ingrediente
from datetime import datetime
class ProductoRepository:

    def __init__(self, session):
        self.session = session

    # -------------------
    # READ
    # -------------------

    def get_all(self):
        stmt = (
            select(Producto)
            .where(Producto.deleted_at.is_(None))
            .options(
                selectinload(Producto.categorias),
                selectinload(Producto.ingredientes),
            )
        )

        productos = self.session.exec(stmt).all()

        for p in productos:
            p.categorias = [
                c for c in p.categorias
                if getattr(c, "deleted_at", None) is None
            ]

            p.ingredientes = [
                i for i in p.ingredientes
                if getattr(i, "deleted_at", None) is None
            ]

        return productos

    def get_by_id(self, producto_id: int):
        stmt = select(Producto).where(
            Producto.id == producto_id,
            Producto.deleted_at.is_(None)
        ).options(
            selectinload(Producto.categorias),
            selectinload(Producto.ingredientes),
        )

        producto = self.session.exec(stmt).first()

        if producto:
            producto.categorias = [
                c for c in producto.categorias
                if c.deleted_at is None
            ]
            producto.ingredientes = [
                i for i in producto.ingredientes
                if i.deleted_at is None
            ]

        return producto

    def get_filtered(self, min_precio, max_precio, limit, offset):
        stmt = select(Producto).where(
            Producto.precio_base >= min_precio,
            Producto.precio_base <= max_precio,
            Producto.deleted_at == None
        ).options(
            selectinload(Producto.categorias),
            selectinload(Producto.ingredientes)
        ).offset(offset).limit(limit)

        return self.session.exec(stmt).all()

    # -------------------
    # CREATE
    # -------------------

    def create_with_relations(self, producto, categorias_ids, ingredientes_ids):
        self.session.add(producto)
        self.session.flush()

        self._set_relations(producto, categorias_ids, ingredientes_ids)

        self.session.commit()

        return self.get_by_id(producto.id)

    # -------------------
    # UPDATE (FIX IMPORTANTE)
    # -------------------

    def update_with_relations(self, producto, data: dict):

        # 🔥 separar relaciones ANTES de tocar el ORM
        categorias_ids = data.pop("categorias_ids", None)
        ingredientes_ids = data.pop("ingredientes_ids", None)

        # actualizar campos normales
        for k, v in data.items():
            setattr(producto, k, v)

        self.session.add(producto)
        self.session.flush()

        # actualizar relaciones
        self._set_relations(producto, categorias_ids, ingredientes_ids)

        self.session.commit()

        return self.get_by_id(producto.id)

    # -------------------
    # DELETE
    # -------------------

    def delete(self, producto):
        producto.deleted_at = datetime.utcnow()
        self.session.add(producto)
        self.session.commit()

    # -------------------
    # RELACIONES M2M
    # -------------------

    def _set_relations(self, producto, categorias_ids, ingredientes_ids):

        if categorias_ids is not None:
            producto.categorias = []

            for cat_id in categorias_ids:
                categoria = self.session.get(Categoria, cat_id)
                if categoria:
                    producto.categorias.append(categoria)

        if ingredientes_ids is not None:
            producto.ingredientes = []

            for ing_id in ingredientes_ids:
                ingrediente = self.session.get(Ingrediente, ing_id)
                if ingrediente:
                    producto.ingredientes.append(ingrediente)
                    
    def _filter_deleted(self, productos):
        for p in productos:
            p.categorias = [
                c for c in p.categorias
                if c.deleted_at is None
            ]
            p.ingredientes = [
                i for i in p.ingredientes
                if i.deleted_at is None
            ]
        return productos