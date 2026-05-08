from fastapi import HTTPException
from app.modules.producto.model import Producto


class ProductoService:

    def __init__(self, repository, uow):
        self.repository = repository
        self.uow = uow

    def get_all(self):
        return self.repository.get_all()

    def get_by_id(self, producto_id: int):
        producto = self.repository.get_by_id(producto_id)

        if not producto:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        return producto

    def get_filtered(self, min_precio, max_precio, limit, offset):
        return self.repository.get_filtered(min_precio, max_precio, limit, offset)


    def create(self, producto: Producto, categorias_ids, ingredientes_ids):
        with self.uow:
            return self.repository.create_with_relations(
                producto,
                categorias_ids,
                ingredientes_ids
            )



    def update(self, producto: Producto, data: dict):
        with self.uow:
            return self.repository.update_with_relations(producto, data)


    def delete(self, producto: Producto):
        with self.uow:
            self.repository.delete(producto)