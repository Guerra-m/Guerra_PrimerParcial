from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.core.database import get_session
from app.modules.producto.model import Producto

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.get("/")
def get_all(session: Session = Depends(get_session)):
    return session.exec(select(Producto)).all()

@router.get("/{producto_id}")
def get_by_id(producto_id: int, session: Session = Depends(get_session)):
    return session.get(Producto, producto_id)