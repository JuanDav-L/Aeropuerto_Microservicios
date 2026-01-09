# ✈️ Sistema de Gestión de Transporte Aéreo

Sistema completo de gestión de vuelos construido con arquitectura de microservicios utilizando FastAPI, MySQL, Redis, RabbitMQ y Docker. Este proyecto demuestra conocimientos en desarrollo backend, arquitectura distribuida, contenedores y buenas prácticas de desarrollo.

## 📋 Tabla de Contenidos

- [Descripción](#-descripción)
- [Arquitectura](#-arquitectura)
- [Tecnologías](#-tecnologías)
- [Microservicios](#-microservicios)
- [Prerrequisitos](#-prerrequisitos)
- [Instalación](#-instalación)
- [Configuración](#-configuración)
- [Uso](#-uso)
- [Documentación API](#-documentación-api)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Seguridad](#-seguridad)
- [Monitoreo](#-monitoreo)
- [Desarrollo](#-desarrollo)

## 🎯 Descripción

Este es un sistema completo de gestión de transporte aéreo que permite gestionar vuelos, reservas, pasajeros, aviones, aeropuertos y escalas. Está diseñado siguiendo principios de arquitectura de microservicios, donde cada servicio es independiente, escalable y tiene su propia base de datos.

### Características Principales

- ✅ **Arquitectura de Microservicios**: Cada servicio es independiente y puede escalarse por separado
- ✅ **API RESTful**: Todos los servicios exponen APIs REST documentadas con Swagger
- ✅ **Comunicación Asíncrona**: Uso de RabbitMQ para mensajería entre servicios
- ✅ **Caché**: Redis para mejorar el rendimiento
- ✅ **Base de Datos Distribuida**: Cada servicio tiene su propia base de datos MySQL
- ✅ **Contenedores Docker**: Todo el sistema se ejecuta en contenedores
- ✅ **Frontend React**: Interfaz de usuario moderna con TypeScript
- ✅ **Monitoreo**: Integración con Prometheus y Grafana
- ✅ **Seguridad**: Autenticación JWT y variables de entorno para credenciales

## 🏗️ Arquitectura

El sistema está compuesto por 6 microservicios principales:

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (React)                        │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│   Pasajeros  │   │   Reservas   │   │    Vuelos    │
│   Service    │   │   Service    │   │   Service    │
└──────────────┘   └──────────────┘   └──────────────┘
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│   Aeropuertos│   │    Aviones   │   │    Escalas   │
│   Service    │   │   Service    │   │   Service    │
└──────────────┘   └──────────────┘   └──────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
    ┌───────┐          ┌────────┐         ┌──────────┐
    │ MySQL │          │ Redis  │         │ RabbitMQ │
    └───────┘          └────────┘         └──────────┘
```

### Comunicación entre Servicios

- **Síncrona**: HTTP/REST para comunicación directa
- **Asíncrona**: RabbitMQ para eventos y mensajería
- **Caché**: Redis para datos frecuentemente consultados

## 🛠️ Tecnologías

### Backend
- **Python 3.11+**: Lenguaje principal
- **FastAPI**: Framework web moderno y rápido
- **SQLAlchemy**: ORM para bases de datos
- **Pydantic**: Validación de datos
- **JWT**: Autenticación y autorización

### Bases de Datos y Almacenamiento
- **MySQL 8.0**: Base de datos relacional
- **Redis**: Sistema de caché en memoria
- **RabbitMQ**: Message broker para comunicación asíncrona

### Frontend
- **React 18**: Biblioteca de UI
- **TypeScript**: Tipado estático
- **Vite**: Build tool moderna

### DevOps y Contenedores
- **Docker**: Contenedores de aplicación
- **Docker Compose**: Orquestación de servicios
- **Prometheus**: Métricas y monitoreo
- **Grafana**: Visualización de métricas

## 🔌 Microservicios

### 1. Pasajeros Service (Puerto 8001)
**Responsabilidad**: Gestión de pasajeros y usuarios del sistema
- Registro y autenticación de usuarios
- CRUD completo de pasajeros
- Gestión de perfiles de usuario
- Validación de datos de pasajeros

**Base de datos**: `airline_pasajeros`

### 2. Reservas Service (Puerto 8002)
**Responsabilidad**: Gestión de reservas y boletos de vuelo
- Creación y gestión de reservas
- Control de disponibilidad de asientos
- Procesamiento de pagos (simulado)
- Cancelaciones y modificaciones

**Base de datos**: `airline_reservas`

**Dependencias**: Pasajeros Service, Vuelos Service, Aviones Service

### 3. Vuelos Service (Puerto 8003)
**Responsabilidad**: Gestión de vuelos, rutas y tripulación
- Creación y programación de vuelos
- Gestión de rutas aéreas
- Asignación de tripulación
- Control de estado de vuelos

**Base de datos**: `airline_vuelos`

**Dependencias**: Aeropuertos Service, Aviones Service, Escalas Service

### 4. Aviones Service (Puerto 8004)
**Responsabilidad**: Gestión de la flota de aviones
- CRUD de aviones
- Control de capacidad y características
- Estado de mantenimiento
- Asignación a vuelos

**Base de datos**: `airline_aviones`

### 5. Aeropuertos Service (Puerto 8005)
**Responsabilidad**: Gestión de aeropuertos
- CRUD de aeropuertos
- Información de ubicaciones
- Conexiones entre aeropuertos

**Base de datos**: `airline_aeropuertos`

### 6. Escalas Service (Puerto 8006)
**Responsabilidad**: Gestión de escalas y conexiones
- Gestión de escalas entre vuelos
- Control de tiempos de conexión
- Validación de rutas complejas

**Base de datos**: `airline_escalas`

**Dependencias**: Vuelos Service, Aeropuertos Service

## 📦 Prerrequisitos

Antes de comenzar, asegúrate de tener instalado:

- **Docker** (versión 20.10 o superior)
- **Docker Compose** (versión 2.0 o superior)
- **Git** para clonar el repositorio

**Opcional para desarrollo local:**
- **Python 3.11+**
- **Node.js 18+** (para el frontend)
- **MySQL 8.0+** (si prefieres ejecutar sin Docker)

## 🚀 Instalación

### 1. Clonar el Repositorio

```bash
git clone <url-del-repositorio>
cd Microservicios
```

### 2. Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto basándote en el ejemplo:

```bash
# En Windows
copy env.example .env

# En Linux/Mac
cp env.example .env
```

### 3. Iniciar los Servicios

```bash
docker-compose up -d
```

Este comando:
- Construye las imágenes Docker de todos los servicios
- Crea las redes necesarias
- Inicializa las bases de datos
- Inicia todos los servicios en segundo plano

### 4. Verificar el Estado

```bash
docker-compose ps
```

Todos los servicios deberían estar en estado "Up".

## ⚙️ Configuración

### Variables de Entorno

El archivo `.env` debe contener las siguientes variables (consulta `env.example` para un ejemplo completo):

#### Base de Datos MySQL
```env
MYSQL_ROOT_PASSWORD=tu_contraseña_segura
MYSQL_USER=root
MYSQL_PASSWORD=tu_contraseña_segura
MYSQL_HOST=mysql
MYSQL_PORT=3306
```

#### Redis
```env
REDIS_HOST=redis
REDIS_PORT=6379
```

#### RabbitMQ
```env
RABBITMQ_DEFAULT_USER=guest
RABBITMQ_DEFAULT_PASS=guest
RABBITMQ_HOST=rabbitmq
RABBITMQ_PORT=5672
```

#### Seguridad (JWT)
```env
SECRET_KEY=genera-una-clave-secreta-muy-segura-aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

#### Usuario Administrador
```env
ADMIN_USERNAME=admin
ADMIN_PASSWORD=tu_contraseña_segura
ADMIN_EMAIL=admin@airline.com
```

### Generar una Clave Segura

```bash
# En Python
python -c "import secrets; print(secrets.token_urlsafe(32))"

# O usando OpenSSL
openssl rand -hex 32
```

## 🎮 Uso

Una vez iniciados los servicios, puedes acceder a:

### Frontend
- **URL**: http://localhost:3000 (si está configurado)
- Interfaz de usuario para gestionar vuelos, reservas y pasajeros

### APIs de Microservicios

| Servicio | URL Base | Documentación Swagger |
|----------|----------|----------------------|
| Pasajeros | http://localhost:8001 | http://localhost:8001/docs |
| Reservas | http://localhost:8002 | http://localhost:8002/docs |
| Vuelos | http://localhost:8003 | http://localhost:8003/docs |
| Aviones | http://localhost:8004 | http://localhost:8004/docs |
| Aeropuertos | http://localhost:8005 | http://localhost:8005/docs |
| Escalas | http://localhost:8006 | http://localhost:8006/docs |

### Herramientas de Monitoreo

- **Prometheus**: http://localhost:9090
- **Grafana**: http://localhost:3000 (configurar después del primer inicio)
- **RabbitMQ Management**: http://localhost:15672 (usuario: guest, contraseña: guest)

## 📚 Documentación API

Cada microservicio incluye documentación interactiva con Swagger UI. Accede a `/docs` en cualquier servicio para:

- Ver todos los endpoints disponibles
- Probar las APIs directamente desde el navegador
- Ver los esquemas de datos
- Entender los códigos de respuesta

### Ejemplo de Uso de API

```bash
# Crear un pasajero
curl -X POST "http://localhost:8001/api/v1/pasajeros/" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Juan",
    "apellido": "Pérez",
    "email": "juan@example.com",
    "telefono": "+1234567890"
  }'

# Obtener todos los vuelos
curl "http://localhost:8003/api/v1/vuelos/"

# Crear una reserva
curl -X POST "http://localhost:8002/api/v1/reservas/" \
  -H "Content-Type: application/json" \
  -d '{
    "pasajero_id": 1,
    "vuelo_id": 1,
    "asiento": "12A"
  }'
```

## 📁 Estructura del Proyecto

```
Microservicios/
├── aeropuertos-service/      # Servicio de aeropuertos
│   ├── app/
│   │   ├── api/              # Endpoints de la API
│   │   ├── models/           # Modelos de base de datos
│   │   ├── schemas/          # Esquemas Pydantic
│   │   └── main.py           # Aplicación principal
│   ├── Dockerfile
│   └── requirements.txt
├── aviones-service/          # Servicio de aviones
├── escalas-service/          # Servicio de escalas
├── pasajeros-service/        # Servicio de pasajeros
├── reservas-service/         # Servicio de reservas
├── vuelos-service/           # Servicio de vuelos
├── frontend/                 # Aplicación React
├── mysql-init/               # Scripts de inicialización de BD
├── docker-compose.yml        # Configuración de Docker Compose
├── prometheus.yml            # Configuración de Prometheus
├── .env.example              # Ejemplo de variables de entorno
└── README.md                 # Este archivo
```

## 🔒 Seguridad

### Buenas Prácticas Implementadas

1. **Variables de Entorno**: Todas las credenciales están en variables de entorno
2. **Autenticación JWT**: Tokens seguros para autenticación
3. **Validación de Datos**: Pydantic para validar todas las entradas
4. **CORS Configurado**: Control de acceso cruzado
5. **Passwords Hasheados**: Contraseñas nunca se almacenan en texto plano

## 📊 Monitoreo

### Prometheus

Prometheus está configurado para recopilar métricas de todos los servicios. Accede a http://localhost:9090 para:

- Ver métricas en tiempo real
- Crear alertas
- Consultar métricas con PromQL

### Grafana

Grafana está disponible en http://localhost:3000 para visualizar las métricas de Prometheus con dashboards personalizados.

### Logs

Ver logs de un servicio específico:

```bash
docker-compose logs -f pasajeros-service
docker-compose logs -f vuelos-service
```

Ver todos los logs:

```bash
docker-compose logs -f
```

## 💻 Desarrollo

### Testing

```bash
# Ejecutar tests de un servicio
cd pasajeros-service
pytest

# Ejecutar todos los tests
find . -name "test_*.py" -exec pytest {} \;
```

## 👤 Autor

Desarrollado como proyecto personal para demostrar conocimientos en arquitectura de microservicios, Python, FastAPI y Docker.