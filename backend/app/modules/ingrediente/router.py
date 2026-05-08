from fastapi import APIRouter, Depends, HTTPException, Path, status
from sqlmodel import Session

from app.core.database import get_session
from app.modules.ingrediente.service import IngredienteService
from app.modules.ingrediente.schema import (
    IngredienteCreate,
    IngredienteUpdate,
    IngredienteRead
)

router = APIRouter(prefix="/ingredientes", tags=["Ingredientes"])


# Dependency del service
def get_service(session: Session = Depends(get_session)):
    return IngredienteService(session)


@router.post("/", response_model=IngredienteRead, status_code=status.HTTP_201_CREATED)
def create(
    data: IngredienteCreate,
    service: IngredienteService = Depends(get_service)
):
    return service.create(data)


@router.get("/", response_model=list[IngredienteRead])
def get_all(
    service: IngredienteService = Depends(get_service)
):
    return service.get_all()


@router.get("/{ingrediente_id}", response_model=IngredienteRead)
def get_by_id(
    ingrediente_id: int = Path(..., gt=0),
    service: IngredienteService = Depends(get_service)
):
    return service.get_by_id(ingrediente_id)


@router.put("/{ingrediente_id}", response_model=IngredienteRead)
def update(
    data: IngredienteUpdate,
    ingrediente_id: int = Path(..., gt=0),
    service: IngredienteService = Depends(get_service)
):
    return service.update(
        ingrediente_id,
        data.model_dump(exclude_unset=True)
    )


@router.delete("/{ingrediente_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
    ingrediente_id: int = Path(..., gt=0),
    service: IngredienteService = Depends(get_service)
):
    service.delete(ingrediente_id)
    return None