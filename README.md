## Requisitos
- Python 3.11+
- Entorno virtual recomendado (`python -m venv venv`)
- Dependencias definidas en `requirements.txt`
- PostgreSQL 15+ para entornos productivos (SQLite se utiliza por defecto en desarrollo)

## Instalación

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp verifactu_backend/.env.example verifactu_backend/.env
```

Edita el archivo `.env` con tus credenciales de base de datos, secretos y URLs permitidas. Por defecto, el proyecto utiliza SQLite si no se define `DATABASE_URL`.

## Migraciones y ejecución

```bash
python verifactu_backend/manage.py migrate
python verifactu_backend/manage.py createsuperuser
python verifactu_backend/manage.py runserver
```

La API REST estará disponible en `http://127.0.0.1:8000/api/` y expone routers para usuarios, empresas, clientes, facturas, líneas, errores, suscripciones, ajustes, temas y logs de auditoría.

## Autenticación

Se utiliza JWT (Simple JWT) con los endpoints:

- `POST /api/token/`: genera `access` y `refresh` tokens y devuelve datos básicos del usuario.
- `POST /api/token/refresh/`: refresca el token de acceso.

## Sincronización AEAT

El endpoint `POST /api/facturas/{id}/sincronizar/` deja preparado el punto de integración con la AEAT mediante servicios SOAP (biblioteca `zeep`). Actualmente devuelve un `202 Accepted` y marca la factura como pendiente para el envío oficial.

## Estructura de Apps

- `usuarios`: autenticación personalizada, roles y logs.
- `empresas`: datos fiscales de cada empresa.
- `clientes`: cartera de clientes por empresa.
- `facturas`: cabeceras, líneas y errores.
- `suscripciones`: control de planes y pagos.
- `configuracion`: ajustes y temas personalizables.

Cada app incorpora `ModelViewSet` protegidos con permisos y filtros por empresa.
