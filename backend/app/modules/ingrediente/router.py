from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.core.database import get_session
from app.modules.ingrediente import service
from app.modules.ingrediente.schema import (
    IngredienteCreate,
    IngredienteUpdate
)

router = APIRouter(prefix="/ingredientes", tags=["Ingredientes"])


@router.post("/")
def create(data: IngredienteCreate, session: Session = Depends(get_session)):
    return service.create(session, data)


@router.get("/")
def get_all(session: Session = Depends(get_session)):
    return service.get_all(session)


@router.get("/{ingrediente_id}")
def get_by_id(ingrediente_id: int, session: Session = Depends(get_session)):
    return service.get_by_id(session, ingrediente_id)


@router.put("/{ingrediente_id}")
def update(
    ingrediente_id: int,
    data: IngredienteUpdate,
    session: Session = Depends(get_session)
):
    return service.update(session, ingrediente_id, data)


@router.delete("/{ingrediente_id}")
def delete(ingrediente_id: int, session: Session = Depends(get_session)):
    return service.delete(session, ingrediente_id)