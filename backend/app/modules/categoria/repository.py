from sqlmodel import select
from app.modules.categoria.model import Categoria
from datetime import datetime


class CategoriaRepository:

    def __init__(self, session):
        self.session = session



    def get_all(self):
        stmt = select(Categoria).where(
            Categoria.deleted_at.is_(None)
        )
        return self.session.exec(stmt).all()

    def get_by_id(self, id: int):
        stmt = select(Categoria).where(
            Categoria.id == id,
            Categoria.deleted_at.is_(None)
        )
        return self.session.exec(stmt).first()


    def add(self, categoria):
        self.session.add(categoria)


    def delete(self, categoria):
        categoria.deleted_at = datetime.utcnow()
        self.session.add(categoria)