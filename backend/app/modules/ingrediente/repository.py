from sqlmodel import Session, select
from app.modules.ingrediente.model import Ingrediente


class IngredienteRepository:

    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.exec(select(Ingrediente)).all()

    def get_by_id(self, ingrediente_id: int):
        return self.session.get(Ingrediente, ingrediente_id)


    def add(self, ingrediente: Ingrediente):
        self.session.add(ingrediente)

    def delete(self, ingrediente: Ingrediente):
        self.session.delete(ingrediente)