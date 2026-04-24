from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.core.database import get_session
from app.modules.categoria.model import Categoria

router = APIRouter(prefix="/categorias", tags=["Categorias"])


@router.get("/")
def get_all(session: Session = Depends(get_session)):
    categorias = session.exec(select(Categoria)).all()
    return categorias