from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.schemas.motos import MotoBase, MotoOut, MotoUpdate
from core.database import get_db

from app.crud import motos as crud_motos

router = APIRouter()

@router.post("/crear", status_code=status.HTTP_201_CREATED)
def create_moto(
    moto: MotoBase,
    db: Session = Depends(get_db),
):
    try:
        crud_motos.create_motos(db, moto)
        return {"message": "MOTO REGISTRADA"}
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/by-placa", response_model=MotoOut)
def get_moto(
    placa: str, 
    db: Session = Depends(get_db),
):
    try:
        moto = crud_motos.get_moto_by_placa(db, placa)
        if not moto:
            raise HTTPException(status_code=404, detail="Motocicleta no encontrada")
        return moto
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/all-motos", response_model = List[MotoOut])
def get_motos(
    db :Session = Depends(get_db)
):
    try:
        moto = crud_motos.get_all_motos(db)
        return moto

    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.put("/by-id/{id_moto}")
def update_moto(id_moto: int, moto: MotoUpdate, db: Session = Depends(get_db)):
    try:
        success = crud_motos.update_moto_by_id(db, id_moto, moto)
        if not success:
            raise HTTPException(status_code=400, detail="No se pudo actualizar la motocicleta")
        return {"message": "Motocicleta actualizada correctamente"}
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/by-id/{id_moto}")
def delete_moto(id_moto: int, db: Session = Depends(get_db)):
    try:
        success = crud_motos.delete_moto_by_id(db, id_moto)
        if not success:
            raise HTTPException(status_code=404, detail="Motocicleta no encontrada")
        return {"message": "Motocicleta eliminada correctamente"}
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail="Error en la base de datos")