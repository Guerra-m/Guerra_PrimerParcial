from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import SQLModel, Session, select
from fastapi import Depends
from app.core.database import engine, get_session
from app.modules.categoria.router import router as categoria_router
from sqlalchemy.orm import selectinload
# from app.modules.ingrediente.router import router as ingrediente_router
# from app.modules.producto.router import router as producto_router
# from app.modules.producto_categoria.router import router as producto_categoria_router
# from app.modules.producto_ingrediente.router import router as producto_ingrediente_router

from app.modules.categoria.model import Categoria  
from app.modules.ingrediente.model import Ingrediente  
from app.modules.producto.model import Producto 
from app.modules.producto_categoria.model import ProductoCategoria  
from app.modules.producto_ingrediente.model import ProductoIngrediente  

@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(
    title="API Parcial FastAPI + SQLModel",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(categoria_router)
# app.include_router(ingrediente_router)
# app.include_router(producto_router)
# app.include_router(producto_categoria_router)
# app.include_router(producto_ingrediente_router)


@app.get("/")
def healthcheck():
    return {"message": "Backend del parcial operativo"}

##Testeo si funciona la app
@app.get("/test-db")
def test_db():
    with Session(engine) as session:
        categoria = Categoria(nombre="Prueba")
        session.add(categoria)
        session.commit()
        return {"msg": "Conexión e inserción OK"}

