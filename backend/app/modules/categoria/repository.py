from app.modules.categoria.model import Categoria
from sqlmodel import select
class CategoriaRepository:

    def __init__(self, session):
        self.session = session

    def create(self, categoria):
        self.repo.add(categoria)

        self.repo.session.flush()
        self.repo.session.refresh(categoria)

        return categoria
    
    def get_all(self):
        return self.session.exec(select(Categoria)).all()

    def get_by_id(self, id):
        return self.session.get(Categoria, id)

    def add(self, categoria):
        self.session.add(categoria)

    def delete(self, categoria):
        self.session.delete(categoria)