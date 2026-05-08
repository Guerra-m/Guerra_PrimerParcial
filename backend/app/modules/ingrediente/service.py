from fastapi import HTTPException
from app.modules.ingrediente.model import Ingrediente
from app.modules.ingrediente.schema import IngredienteRead
from datetime import datetime
class IngredienteService:

    def __init__(self, repo, uow):
        self.repo = repo
        self.uow = uow

    # -----------------
    # READ
    # -----------------

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, ingrediente_id: int):
        ingrediente = self.repo.get_by_id(ingrediente_id)

        if not ingrediente:
            raise HTTPException(status_code=404, detail="Ingrediente no encontrado")

        return ingrediente

    # -----------------
    # CREATE
    # -----------------

    def create(self, data):
        ingrediente = Ingrediente(**data.model_dump())

        with self.uow as uow:
            uow.session.add(ingrediente)
            uow.session.flush()
            uow.session.refresh(ingrediente)
            uow.session.expunge(ingrediente)

        return ingrediente

    # -----------------
    # UPDATE
    # -----------------

    def update(self, ingrediente_id: int, data):
        with self.uow as uow:
            ingrediente = uow.session.get(Ingrediente, ingrediente_id)

            if not ingrediente:
                raise HTTPException(status_code=404, detail="Ingrediente no encontrado")

            for key, value in data.items():
                setattr(ingrediente, key, value)

            uow.session.add(ingrediente)
            uow.session.flush()
            uow.session.refresh(ingrediente)

            uow.session.expunge(ingrediente)  

        return IngredienteRead.model_validate(ingrediente)

    # -----------------
    # DELETE
    # -----------------

    def delete(self, ingrediente_id: int):
        with self.uow as uow:
            ingrediente = uow.session.get(Ingrediente, ingrediente_id)

            if not ingrediente:
                raise HTTPException(status_code=404, detail="Ingrediente no encontrado")

            # 🔥 SOFT DELETE
            ingrediente.deleted_at = datetime.utcnow()

            uow.session.add(ingrediente)
            uow.session.commit()