# Vehicle Maintenance System (VMS)
Web application for tracking vehicle maintenance. Monitors oil/filter changes, timing belts, and inspections by mileage, plus fuel and repair logs.

## Features
- **Maintenance tracking:** mileage-based reminders for oil/filter changes, timing belt replacements, and technical inspections.
- **History logs:** records of refueling and repair work.
- **Backend & caching:** async REST API with Redis caching and database migrations via Alembic.

## Tech Stack
- **Backend:** Python, FastAPI, SQLAlchemy (async), Pydantic, Alembic
- **Database & Cache:** PostgreSQL, Redis
- **Frontend:** Vanilla JavaScript, HTML, CSS, Tailwind CSS
- **Infrastructure:** Docker, Docker Compose

## Quick Start (Docker)

1. Clone the repository:
   ```bash
   git clone https://github.com/OleksandrLubinskij/Vehicle_maintenance_system.git
   
   cd Vehicle_maintenance_system
   ```
   
2. Create a .env file based on .env.example (if available) and configure your database, Redis, and secret key variables.
``` env
DB_USER = 

DB_PASSWORD = 

DB_NAME = 

DB_URL=""

REDIS_URL=

REDIS_PASSWORD = 

SECRET_KEY=

ALGORITHM=

ACCESS_TOKEN_EXPIRE_MINUTES=

  

ADMIN_LOGIN=

ADMIN_PASSWORD=

  

BUCKET_NAME=

ENDPOINT_URL=

ACCESS_KEY=

SECRET_S3_KEY=

  

CAR_PHOTOS_URl =
```

3. Build the containers:
``` bash
docker compose --build
```

4. Apply database migrations:
``` bash
docker compose exec web alembic upgrade head
```

5. Start the appication:
``` bash
docker compose up
```


Open the interactive API documentation at http://localhost:8000/docs (adjust the port if different in your config).
