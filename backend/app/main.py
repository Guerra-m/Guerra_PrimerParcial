from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Session, select
from fastapi import Depends
from app.core.database import engine, get_session

from app.modules.categoria.router import router as categoria_router
from sqlalchemy.orm import selectinload
from app.modules.ingrediente.router import router as ingrediente_router
from app.modules.producto.router import router as producto_router
from app.modules.producto_categoria.router import router as producto_categoria_router
from app.modules.producto_ingrediente.router import router as producto_ingrediente_router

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

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(categoria_router)
app.include_router(ingrediente_router)
app.include_router(producto_router)
app.include_router(producto_categoria_router)
app.include_router(producto_ingrediente_router)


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

@app.get("/test-seed")
def seed(session: Session = Depends(get_session)):

    # Categorías
    comida = Categoria(nombre="Comida", descripcion="Platos")
    bebidas = Categoria(nombre="Bebidas", descripcion="Drinks")
    postres = Categoria(nombre="Postres")

    session.add(comida)
    session.add(bebidas)
    session.add(postres)

    # Ingredientes
    carne = Ingrediente(nombre="Carne")
    azucar = Ingrediente(nombre="Azúcar")
    harina = Ingrediente(nombre="Harina")

    session.add(carne)
    session.add(azucar)
    session.add(harina)

    # Productos
    hamburguesa = Producto(nombre="Hamburguesa", precio_base=10)
    coca = Producto(nombre="Coca Cola", precio_base=3)
    torta = Producto(nombre="Torta", precio_base=8)

    session.add(hamburguesa)
    session.add(coca)
    session.add(torta)

    session.commit()

    return {"msg": "Seed cargado correctamente"}
