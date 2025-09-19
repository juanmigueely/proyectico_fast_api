from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.schemas.repuestos import RepuestoBase, RepuestoOut, RepuestoUpdate
from core.database import get_db

from app.crud import repuestos as crud_repuestos

router = APIRouter()

@router.post("/crear", status_code=status.HTTP_201_CREATED)
def create_repuesto(
    repuesto: RepuestoBase,
    db: Session = Depends(get_db),
):
    try:
        crud_repuestos.create_repuestos(db, repuesto)
        return {"message": "REPUESTO REGISTRADO"}
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/by-id", response_model=RepuestoOut)
def get_repuesto(
    id_repuesto: str, 
    db: Session = Depends(get_db),
):
    try:
        repuesto = crud_repuestos.get_repuesto_by_id(db, id_repuesto)
        if not repuesto:
            raise HTTPException(status_code=404, detail="Repuesto no encontrado")
        return repuesto
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/all-repuestos", response_model = List[RepuestoOut])
def get_repuestos(
    db :Session = Depends(get_db)
):
    try:
        repuesto = crud_repuestos.get_all_repuestos(db)
        return repuesto

    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.put("/by-id/{id_repuesto}")
def update_repuesto(id_repuesto: int, repuesto: RepuestoUpdate, db: Session = Depends(get_db)):
    try:
        success = crud_repuestos.update_repuesto_by_id(db, id_repuesto, repuesto)
        if not success:
            raise HTTPException(status_code=400, detail="No se pudo actualizar el repuesto")
        return {"message": "Repuesto actualizada correctamente"}
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/by-id/{id_repuesto}")
def delete_repuesto(id_repuesto: int, db: Session = Depends(get_db)):
    try:
        success = crud_repuestos.delete_repuesto_by_id(db, id_repuesto)
        if not success:
            raise HTTPException(status_code=404, detail="Repuesto no encontrada")
        return {"message": "Repuesto eliminada correctamente"}
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail="Error en la base de datos")