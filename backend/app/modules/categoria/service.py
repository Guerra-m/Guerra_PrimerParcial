from app.modules.categoria.schema import CategoriaRead

from datetime import datetime
class CategoriaService:

    def __init__(self, repo, uow):
        self.repo = repo
        self.uow = uow

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, id):
        return self.repo.get_by_id(id)

    def create(self, categoria):
        with self.uow as uow:
            uow.session.add(categoria)
            uow.session.flush()
            uow.session.refresh(categoria)

            return CategoriaRead.model_validate(categoria)

    def update(self, categoria, data):
        with self.uow as uow:
            for k, v in data.items():
                setattr(categoria, k, v)

            uow.session.add(categoria)
            uow.session.flush()
            uow.session.refresh(categoria)

            return CategoriaRead.model_validate(categoria)

    def delete(self, categoria):
        with self.uow as uow:
            categoria.deleted_at = datetime.utcnow()
            uow.session.add(categoria)