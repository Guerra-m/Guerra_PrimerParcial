from sqlmodel import Session, select
from fastapi import HTTPException

from app.modules.ingrediente.model import Ingrediente


class IngredienteService:

    def __init__(self, session: Session):
        self.session = session

    def create(self, data):
        ingrediente = Ingrediente(**data.model_dump())
        self.session.add(ingrediente)
        self.session.commit()
        self.session.refresh(ingrediente)
        return ingrediente

    def get_all(self):
        return self.session.exec(select(Ingrediente)).all()

    def get_by_id(self, ingrediente_id: int):
        ingrediente = self.session.get(Ingrediente, ingrediente_id)

        if not ingrediente:
            raise HTTPException(status_code=404, detail="Ingrediente no encontrado")

        return ingrediente

    def update(self, ingrediente_id: int, data):
        ingrediente = self.session.get(Ingrediente, ingrediente_id)

        if not ingrediente:
            raise HTTPException(status_code=404, detail="Ingrediente no encontrado")

        for key, value in data.items():
            setattr(ingrediente, key, value)

        self.session.add(ingrediente)
        self.session.commit()
        self.session.refresh(ingrediente)

        return ingrediente

    def delete(self, ingrediente_id: int):
        ingrediente = self.session.get(Ingrediente, ingrediente_id)

        if not ingrediente:
            raise HTTPException(status_code=404, detail="Ingrediente no encontrado")

        self.session.delete(ingrediente)
        self.session.commit()

        return {"message": "Ingrediente eliminado"}