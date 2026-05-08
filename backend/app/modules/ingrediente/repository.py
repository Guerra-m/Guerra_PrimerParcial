from sqlmodel import Session, select
from app.modules.ingrediente.model import Ingrediente
from datetime import datetime

class IngredienteRepository:

    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.exec(
            select(Ingrediente).where(
                Ingrediente.deleted_at.is_(None)
            )
        ).all()

    def get_by_id(self, id: int):
        return self.session.exec(
            select(Ingrediente).where(
                Ingrediente.id == id,
                Ingrediente.deleted_at.is_(None)
            )
        ).first()


    def add(self, ingrediente: Ingrediente):
        self.session.add(ingrediente)

    def delete(self, ingrediente):
        ingrediente.deleted_at = datetime.utcnow()
        self.session.add(ingrediente)
        self.session.commit()