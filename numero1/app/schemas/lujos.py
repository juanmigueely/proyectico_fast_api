from typing import Optional
from pydantic import BaseModel, Field

class LujoBase(BaseModel):
    nombre: str = Field(min_length=3, max_length=200)
    valor: int

class LujoOut(LujoBase):
    id_lujo: int

    