from fastapi import APIRouter, Depends, HTTPException, Path, Query
from typing import Annotated

from app.core.uow import UnitOfWork
from app.modules.producto.repository import ProductoRepository
from app.modules.producto.service import ProductoService
from app.modules.producto.model import Producto
from app.modules.producto.schema import (
    ProductoCreate,
    ProductoRead,
    ProductoUpdate
)

router = APIRouter(prefix="/productos", tags=["Productos"])


def get_service():
    with UnitOfWork() as uow:
        repo = ProductoRepository(uow.session)
        service = ProductoService(repo)
        yield service


@router.get("/", response_model=list[ProductoRead])
def get_all(
    service: Annotated[ProductoService, Depends(get_service)],
    min_precio: float = Query(0, ge=0),
    max_precio: float = Query(100000, ge=0),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    return service.get_filtered(min_precio, max_precio, limit, offset)


@router.get("/{producto_id}", response_model=ProductoRead)
def get_by_id(
    producto_id: int = Path(..., gt=0),
    service: Annotated[ProductoService, Depends(get_service)] = None,
):
    producto = service.get_by_id(producto_id)

    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return producto


@router.post("/", response_model=ProductoRead, status_code=201)
def create(
    data: ProductoCreate,
    service: Annotated[ProductoService, Depends(get_service)]
):
    producto = Producto(**data.model_dump())

    return service.create(
        producto,
        data.categorias_ids,
        data.ingredientes_ids
    )


@router.put("/{producto_id}", response_model=ProductoRead)
def update(
    producto_id: int,
    data: ProductoUpdate,
    service: Annotated[ProductoService, Depends(get_service)]
):

    producto = service.get_by_id(producto_id)

    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return service.update(
        producto,
        data.model_dump(exclude_unset=True)
    )

@router.delete("/{producto_id}", status_code=204)
def delete(
    producto_id: int,
    service: Annotated[ProductoService, Depends(get_service)]
):

    producto = service.get_by_id(producto_id)

    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    service.delete(producto)