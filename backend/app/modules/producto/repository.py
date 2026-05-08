from sqlmodel import select
from sqlalchemy.orm import selectinload, with_loader_criteria

from app.modules.producto.model import Producto
from app.modules.categoria.model import Categoria
from app.modules.ingrediente.model import Ingrediente
from datetime import datetime


class ProductoRepository:

    def __init__(self, session):
        self.session = session


    def get_all(self):
        stmt = select(Producto).options(
            selectinload(Producto.categorias),
            selectinload(Producto.ingredientes),

            with_loader_criteria(
                Categoria,
                Categoria.deleted_at.is_(None),
                include_aliases=True
            ),

            with_loader_criteria(
                Ingrediente,
                Ingrediente.deleted_at.is_(None),
                include_aliases=True
            )
        )

        return self.session.exec(stmt).all()

    def get_by_id(self, producto_id: int):
        stmt = select(Producto).where(
            Producto.id == producto_id
        ).options(
            selectinload(Producto.categorias),
            selectinload(Producto.ingredientes),

            with_loader_criteria(
                Categoria,
                Categoria.deleted_at.is_(None),
                include_aliases=True
            ),

            with_loader_criteria(
                Ingrediente,
                Ingrediente.deleted_at.is_(None),
                include_aliases=True
            )
        )

        return self.session.exec(stmt).first()

    def get_filtered(self, min_precio, max_precio, limit, offset):
        stmt = select(Producto).where(
            Producto.precio_base >= min_precio,
            Producto.precio_base <= max_precio,
            Producto.deleted_at.is_(None)
        ).options(
            selectinload(Producto.categorias),
            selectinload(Producto.ingredientes),

            with_loader_criteria(
                Categoria,
                Categoria.deleted_at.is_(None),
                include_aliases=True
            ),

            with_loader_criteria(
                Ingrediente,
                Ingrediente.deleted_at.is_(None),
                include_aliases=True
            )
        ).offset(offset).limit(limit)

        return self.session.exec(stmt).all()


    def create_with_relations(self, producto, categorias_ids, ingredientes_ids):
        self.session.add(producto)
        self.session.flush()

        self._set_relations(producto, categorias_ids, ingredientes_ids)

        self.session.commit()
        return self.get_by_id(producto.id)



    def update_with_relations(self, producto, data: dict):

        categorias_ids = data.pop("categorias_ids", None)
        ingredientes_ids = data.pop("ingredientes_ids", None)

        for k, v in data.items():
            setattr(producto, k, v)

        self.session.add(producto)
        self.session.flush()

        self._set_relations(producto, categorias_ids, ingredientes_ids)

        self.session.commit()

        return self.get_by_id(producto.id)


    def delete(self, producto):
        producto.deleted_at = datetime.utcnow()
        self.session.add(producto)
        self.session.commit()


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