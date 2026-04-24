from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.core.database import get_session
from app.modules.categoria.model import Categoria
from app.modules.categoria.schema import CategoriaCreate
router = APIRouter(prefix="/categorias", tags=["Categorias"])


@router.get("/")
def get_all(session: Session = Depends(get_session)):
    categorias = session.exec(select(Categoria)).all()
    return categorias

@router.post("/")
def create_categoria(
    data: CategoriaCreate,
    session: Session = Depends(get_session)
):
    categoria = Categoria(**data.model_dump())

    session.add(categoria)
    session.commit()
    session.refresh(categoria)

    return categoria