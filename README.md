# Plataforma Django Enterprise con Ambientes QA y Producción

Arquitectura profesional con separación de ambientes, Gunicorn, PostgreSQL y Nginx, orientada a despliegues reales en Linux.

## Descripción

Este proyecto implementa dos stacks independientes (`qa` y `production`) con configuraciones diferenciadas para pruebas y operación.

## ¿Qué hace este proyecto?

- Despliega Django con Gunicorn en contenedor.
- Usa PostgreSQL dedicado por ambiente.
- Aplica Nginx por ambiente con configuración separada.
- Mantiene variables independientes en `.env.qa` y `.env.prod`.

## Características Principales

| Característica | Descripción |
|---|---|
| Ambientes separados | QA y PROD aislados a nivel compose/DB/Nginx |
| WSGI productivo | Gunicorn para ejecución Django |
| Configuración por entorno | Archivos `.env` y `conf` dedicados |
| Escenario enterprise | Patrón estándar de despliegue Linux |

## Stack Tecnológico

- Django 5
- Gunicorn
- PostgreSQL 16
- Nginx
- Docker Compose

## Instalación y Uso

### Levantar QA

```bash
docker compose --env-file .env.qa -f docker-compose.qa.yml up -d --build
```

- Health QA: `http://localhost:8087/health/`
- Ambiente QA: `http://localhost:8087/env/`

### Levantar Producción

```bash
docker compose --env-file .env.prod -f docker-compose.prod.yml up -d --build
```

- Health PROD: `http://localhost:8088/health/`
- Ambiente PROD: `http://localhost:8088/env/`

## Variables de Entorno Clave

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `QA_PORT` / `PROD_PORT`

## Estructura del Proyecto

```text
.
├── Dockerfile
├── docker-compose.qa.yml
├── docker-compose.prod.yml
├── .env.qa
├── .env.prod
├── app/
│   ├── manage.py
│   ├── requirements.txt
│   └── calendario/
│       ├── settings.py
│       ├── urls.py
│       └── wsgi.py
└── nginx/
    ├── qa.conf
    └── prod.conf
```

## Casos de Uso

- Apps internas con ciclo QA -> PROD.
- Deploys con control de riesgos por ambiente.
- Portafolio de arquitectura DevOps avanzada.

---

## ‍ Desarrollado por Isaac Esteban Haro Torres

**Ingeniero en Sistemas · Full Stack · Automatización · Data**

-  Email: zackharo1@gmail.com
-  WhatsApp: 098805517
-  GitHub: https://github.com/ieharo1
-  Portafolio: https://ieharo1.github.io/portafolio-isaac.haro/

---

##  Licencia

© 2026 Isaac Esteban Haro Torres - Todos los derechos reservados.
