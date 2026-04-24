from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.core.database import get_session
from app.modules.producto_categoria import service
from app.modules.producto_categoria.schema import ProductoCategoriaCreate

router = APIRouter(prefix="/producto-categoria", tags=["ProductoCategoria"])


@router.post("/")
def create(data: ProductoCategoriaCreate, session: Session = Depends(get_session)):
    return service.create_relation(
        session,
        data.producto_id,
        data.categoria_id,
        data.es_principal
    )


@router.delete("/")
def delete(producto_id: int, categoria_id: int, session: Session = Depends(get_session)):
    deleted = service.delete_relation(session, producto_id, categoria_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Relación no encontrada")

    return {"message": "Relación eliminada"}


@router.get("/producto/{producto_id}")
def by_producto(producto_id: int, session: Session = Depends(get_session)):
    return service.get_by_producto(session, producto_id)


@router.get("/categoria/{categoria_id}")
def by_categoria(categoria_id: int, session: Session = Depends(get_session)):
    return service.get_by_categoria(session, categoria_id)