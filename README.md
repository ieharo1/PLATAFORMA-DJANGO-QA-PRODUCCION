# CalendarioFechaHora - Django + Nginx + PostgreSQL (QA/PROD)

Este repo queda con una arquitectura de despliegue profesional separando QA y Produccion.

## Arquitectura

- `Dockerfile`: build unico para Django + Gunicorn.
- `docker-compose.qa.yml`: stack QA (`django-qa`, `db-qa`, `nginx-qa`).
- `docker-compose.prod.yml`: stack PROD (`django-prod`, `db-prod`, `nginx-prod`).
- `nginx/qa.conf` y `nginx/prod.conf`: policies separadas por ambiente.
- `.env.qa` y `.env.prod`: variables independientes.

## Levantar QA

```bash
docker compose --env-file .env.qa -f docker-compose.qa.yml up -d --build
```

QA: `http://localhost:8087/health/`

## Levantar Produccion

```bash
docker compose --env-file .env.prod -f docker-compose.prod.yml up -d --build
```

PROD: `http://localhost:8088/health/`

## Variables a cambiar

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`
- `QA_PORT` y `PROD_PORT`

## Valor para perfil

- Separacion real de ambientes QA/PROD.
- Patron enterprise de deployment en Linux con Nginx delante de Gunicorn.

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
