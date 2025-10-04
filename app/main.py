from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.db import Base, engine
from app.routers import gift_routers
from app.models import gift, category

# Criar as tabelas do banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Lista de Presentes - Chá de Casa Nova")

# Arquivos estáticos (imagens, CSS, JS)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Inclui as rotas
app.include_router(gift_routers.router)