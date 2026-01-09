import os
from sqlalchemy.orm import Session
from ..core.database import SessionLocal
from ..models.usuario import Usuario
from ..core.security import get_password_hash
from ..core.logger import logger

def update_admin_password():
    db = SessionLocal()
    try:
        # Buscar el usuario admin
        admin_email = os.getenv("ADMIN_EMAIL", "admin@airline.com")
        admin = db.query(Usuario).filter(Usuario.email == admin_email).first()
        if not admin:
            logger.error(f"Usuario admin ({admin_email}) no encontrado")
            return
        
        # Obtener nueva contraseña desde variables de entorno o usar por defecto
        new_password = os.getenv("NEW_ADMIN_PASSWORD", "changeme")
        new_hash = get_password_hash(new_password)
        
        # Actualizar el hash
        admin.password_hash = new_hash
        db.commit()
        
        logger.info("Contraseña de admin actualizada exitosamente")
        logger.info(f"Email: {admin_email}")
        logger.info(f"Nuevo hash generado (no mostrar la contraseña por seguridad)")
    except Exception as e:
        logger.error(f"Error al actualizar contraseña: {str(e)}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_admin_password() 