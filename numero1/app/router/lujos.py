from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.schemas.lujos import LujoBase, LujoOut
from core.database import get_db

from app.crud import lujos as crud_lujos

router = APIRouter()

@router.post("/crear", status_code=status.HTTP_201_CREATED)
def create_lujo(
    lujo: LujoBase,
    db: Session = Depends(get_db),
):
    try:
        crud_lujos.create_lujo(db, lujo)
        return {"message": "LUJO REGISTRADO"}
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))

