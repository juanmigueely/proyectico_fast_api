from typing import Optional
from pydantic import BaseModel, Field

class MotoBase(BaseModel):
    placa: str = Field(min_length=6, max_length=6)
    nombre_propietario: str = Field(min_length=5, max_length=50)
    telefono_propietario: str = Field(min_length=10, max_length=10)

class MotoOut(MotoBase):
    id_moto: int

class MotoUpdate(BaseModel):
    placa: Optional[str] = Field(default=None, min_length=6, max_length=6)
    nombre_propietario: Optional[str] = Field(default=None, min_length=5, max_length=50)
    telefono_propietario: Optional[str] = Field(default=None, min_length=10, max_length=10)