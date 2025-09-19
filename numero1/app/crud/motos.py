from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

import logging

from app.schemas.motos import MotoBase, MotoUpdate

logger = logging.getLogger(__name__)

def create_motos(db: Session, moto: MotoBase):
    try:
        sentencia = text("""INSERT INTO motos (
                            placa, 
                            nombre_propietario, 
                            telefono_propietario
                            ) VALUES (
                                :placa, 
                                :nombre_propietario, 
                                :telefono_propietario)""")
        db.execute(sentencia, moto.model_dump())
        db.commit()
        return True
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Error al registrar la motocicleta: {e}")
        raise Exception("Error de base de datos al registrar la motocicleta")
    
def get_moto_by_placa(db: Session, placa: int):
    try:
        query = text("""SELECT *
                        FROM motos
                        WHERE placa = :placa""")
        result = db.execute(query, {"placa": placa}).mappings().first()
        return result
    except SQLAlchemyError as e:
        logger.error(f"Error al obtener la motocicleta por placa: {e}")
        raise Exception("Error de base de datos al obtener la motocicleta")
    
def get_all_motos(db: Session):
    try:
        query = text("""SELECT *
                        FROM motos""")
        result = db.execute(query).mappings().all()
        return result
    except SQLAlchemyError as e:
        logger.error(f"Error al obtener las motocicletas: {e}")
        raise Exception("Error de base de datos al obtener las motocicletas")
    
def update_moto_by_id(db: Session, id_moto: int, moto: MotoUpdate):
    try:
        # Solo los campos enviados por el cliente
        moto_data = moto.model_dump(exclude_unset=True)
        if not moto_data:
            return False  # nada que actualizar

        # Construir dinámicamente la sentencia UPDATE
        set_clauses = ", ".join([f"{key} = :{key}" for key in moto_data.keys()])
        sentencia = text(f"""
            UPDATE motos 
            SET {set_clauses}
            WHERE id_moto = :id_moto
        """)

        # Agregar el id_usuario
        moto_data["id_moto"] = id_moto

        result = db.execute(sentencia, moto_data)
        db.commit()

        return result.rowcount > 0
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Error al actualizar la motocicleta {id_moto}: {e}")
        raise Exception("Error de base de datos al actualizar la motocicleta")


def delete_moto_by_id(db: Session, id_moto: int):
    try:
        sentencia = text("DELETE FROM motos WHERE id_moto = :id_moto")
        result = db.execute(sentencia, {"id_moto": id_moto})
        db.commit()
        return result.rowcount > 0  # True si se eliminó algo
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Error al eliminar la motocicleta {id_moto}: {e}")
        raise Exception("Error de base de datos al eliminar la motocicleta")