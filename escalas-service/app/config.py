from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    # Configuración de la base de datos
    MYSQL_HOST: str = os.getenv("MYSQL_HOST", "mysql")
    MYSQL_PORT: int = int(os.getenv("MYSQL_PORT", "3306"))
    MYSQL_USER: str = os.getenv("MYSQL_USER", "root")
    MYSQL_PASSWORD: str = os.getenv("MYSQL_PASSWORD", "changeme")
    MYSQL_DATABASE: str = os.getenv("MYSQL_DATABASE", "airline_escalas")
    
    # Configuración de la API
    API_V1_STR: str = "/api/v1"
    API_PREFIX: str = "/api/v1"  # Agregado para compatibilidad
    PROJECT_NAME: str = "Servicio de Escalas"
    VERSION: str = "1.0.0"
    
    # Configuración del servicio
    SERVICE_HOST: str = os.getenv("SERVICE_HOST", "0.0.0.0")
    SERVICE_PORT: int = int(os.getenv("SERVICE_PORT", "8006"))
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # Configuración de seguridad
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-this-secret-key-in-production")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    # Configuración de otros servicios
    VUELOS_SERVICE_URL: str = os.getenv("VUELOS_SERVICE_URL", "http://vuelos-service:8003/api/v1")
    AEROPUERTOS_SERVICE_URL: str = os.getenv("AEROPUERTOS_SERVICE_URL", "http://aeropuertos-service:8005/api/v1")
    
    class Config:
        env_file = ".env"

settings = Settings() 