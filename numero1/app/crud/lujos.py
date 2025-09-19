from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

import logging

from app.schemas.lujos import LujoBase

logger = logging.getLogger(__name__)

def create_lujo(db: Session, lujo: LujoBase):
    try:
        sentencia = text("""INSERT INTO lujos (
                            nombre, 
                            valor
                            ) VALUES (
                                :nombre, 
                                :valor)""")
        db.execute(sentencia, lujo.model_dump())
        db.commit()
        return True
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Error al registrar el lujo: {e}")
        raise Exception("Error de base de datos al registrar el lujo")
    