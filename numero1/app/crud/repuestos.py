from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

import logging

from app.schemas.repuestos import RepuestoBase, RepuestoUpdate

logger = logging.getLogger(__name__)

def create_repuestos(db: Session, repuesto: RepuestoBase):
    try:
        sentencia = text("""INSERT INTO repuestos (
                            nombre, 
                            cantidad
                            ) VALUES (
                                :nombre, 
                                :cantidad)""")
        db.execute(sentencia, repuesto.model_dump())
        db.commit()
        return True
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Error al registrar el repuesto: {e}")
        raise Exception("Error de base de datos al registrar el repuesto")
    
def get_repuesto_by_id(db: Session, id_repuesto: int):
    try:
        query = text("""SELECT *
                        FROM repuestos
                        WHERE id_repuesto = :id_repuesto""")
        result = db.execute(query, {"id_repuesto": id_repuesto}).mappings().first()
        return result
    except SQLAlchemyError as e:
        logger.error(f"Error al obtener el repuesto por id: {e}")
        raise Exception("Error de base de datos al obtener el repuesto")
    
def get_all_repuestos(db: Session):
    try:
        query = text("""SELECT *
                        FROM repuestos""")
        result = db.execute(query).mappings().all()
        return result
    except SQLAlchemyError as e:
        logger.error(f"Error al obtener los repuestos: {e}")
        raise Exception("Error de base de datos al obtener los repuestos")
    
def update_repuesto_by_id(db: Session, id_repuesto: int, repuesto: RepuestoUpdate):
    try:
        # Solo los campos enviados por el cliente
        repuesto_data = repuesto.model_dump(exclude_unset=True)
        if not repuesto_data:
            return False  # nada que actualizar

        # Construir dinámicamente la sentencia UPDATE
        set_clauses = ", ".join([f"{key} = :{key}" for key in repuesto_data.keys()])
        sentencia = text(f"""
            UPDATE repuestos 
            SET {set_clauses}
            WHERE id_repuesto = :id_repuesto
        """)

        # Agregar el id_usuario
        repuesto_data["id_repuesto"] = id_repuesto

        result = db.execute(sentencia, repuesto_data)
        db.commit()

        return result.rowcount > 0
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Error al actualizar el repuesto {id_repuesto}: {e}")
        raise Exception("Error de base de datos al actualizar el repuesto")


def delete_repuesto_by_id(db: Session, id_repuesto: int):
    try:
        sentencia = text("DELETE FROM repuestos WHERE id_repuesto = :id_repuesto")
        result = db.execute(sentencia, {"id_repuesto": id_repuesto})
        db.commit()
        return result.rowcount > 0  # True si se eliminó algo
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Error al eliminar el repuesto {id_moto}: {e}")
        raise Exception("Error de base de datos al eliminar el repuesto")