from sqlmodel import Session, select
from app.modules.producto.model import Producto


class ProductoService:

    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.exec(select(Producto)).all()

    def get_by_id(self, producto_id: int):
        return self.session.get(Producto, producto_id)

    def create(self, producto: Producto):
        self.session.add(producto)
        self.session.commit()
        self.session.refresh(producto)
        return producto

    def update(self, db_producto: Producto, data: dict):
        for key, value in data.items():
            setattr(db_producto, key, value)

        self.session.add(db_producto)
        self.session.commit()
        self.session.refresh(db_producto)
        return db_producto

    def delete(self, db_producto: Producto):
        self.session.delete(db_producto)
        self.session.commit()