from app.modules.producto.repository import ProductoRepository
from app.modules.producto.model import Producto


class ProductoService:

    def __init__(self, repository: ProductoRepository):
        self.repository = repository

    def get_all(self):
        return self.repository.get_all()

    def get_by_id(self, producto_id: int):
        return self.repository.get_by_id(producto_id)

    def get_filtered(self, min_precio, max_precio, limit, offset):
        return self.repository.get_filtered(min_precio, max_precio, limit, offset)

    def create(self, producto: Producto, categorias_ids, ingredientes_ids):

        return self.repository.create_with_relations(
            producto,
            categorias_ids,
            ingredientes_ids
        )

    def update(self, producto: Producto, data: dict):

        return self.repository.update_with_relations(producto, data)

    def delete(self, producto: Producto):
        self.repository.delete(producto)