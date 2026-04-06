# CarSensor Parser & Viewer

## Stack
- **Scraper**: Python + Playwright + Celery (every hour)
- **Backend**: FastAPI + PostgreSQL + JWT
- **Frontend**: Next.js 14 + Tailwind CSS

## Quick Start

```bash
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/docs
- Login: `admin` / `admin123`

## Project Structure

```
├── docker-compose.yml
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI app
│   │   ├── models.py        # SQLAlchemy models
│   │   ├── schemas.py       # Pydantic schemas
│   │   ├── database.py      # DB connection
│   │   ├── auth.py          # JWT auth
│   │   ├── scraper.py       # Playwright scraper
│   │   ├── translator.py    # JP→EN dictionary
│   │   ├── celery_app.py    # Celery + beat scheduler
│   │   └── api/
│   │       ├── auth.py      # POST /auth/login
│   │       └── cars.py      # GET /cars, GET /cars/{id}
│   ├── requirements.txt
│   └── Dockerfile
└── frontend/
    ├── src/
    │   ├── app/
    │   │   ├── login/page.tsx
    │   │   ├── cars/page.tsx
    │   │   └── cars/[id]/page.tsx
    │   ├── components/
    │   │   ├── CarCard.tsx
    │   │   ├── FilterBar.tsx
    │   │   └── Pagination.tsx
    │   └── lib/api.ts
    └── Dockerfile
```

## API Endpoints

### POST /auth/login
```json
{ "username": "admin", "password": "admin123" }
```

### GET /cars
Query params: `brand`, `model`, `year_min`, `year_max`, `price_min`, `price_max`,
`mileage_max`, `transmission`, `fuel_type`, `body_type`,
`sort_by`, `sort_order`, `page`, `page_size`

### GET /cars/{id}

## Manual scrape trigger

```bash
docker-compose exec worker celery -A app.celery_app call app.celery_app.scrape_task
```

## Deploy (Railway / Render)

1. Push to GitHub
2. Connect repo to Railway
3. Add env vars from `backend/.env`
4. Set `NEXT_PUBLIC_API_URL` to your backend URL in frontend service
