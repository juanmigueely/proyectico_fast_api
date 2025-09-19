from fastapi import FastAPI
from app.router import motos
from app.router import repuestos
from app.router import lujos

app = FastAPI()

app.include_router(motos.router, prefix="/motos", tags=["motos"])
app.include_router(repuestos.router, prefix="/repuestos", tags=["repuestos"])
app.include_router(lujos.router, prefix="/lujos", tags=["lujos"])