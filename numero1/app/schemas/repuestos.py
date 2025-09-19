from typing import Optional
from pydantic import BaseModel, Field

class RepuestoBase(BaseModel):
    nombre: str = Field(min_length=3, max_length=200)
    cantidad: int

class RepuestoOut(RepuestoBase):
    id_repuesto: int

class RepuestoUpdate(BaseModel):
    nombre: Optional[str] = Field(default=None, min_length=3, max_length=200)
    cantidad: Optional[int]
    