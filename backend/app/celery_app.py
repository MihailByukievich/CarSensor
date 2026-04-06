from celery import Celery
from celery.schedules import crontab
from app.config import settings

celery_app = Celery("carsensor", broker=settings.REDIS_URL, backend=settings.REDIS_URL)

celery_app.conf.beat_schedule = {
    "scrape-every-hour": {
        "task": "app.celery_app.scrape_task",
        "schedule": crontab(minute=0),  # каждый час
    }
}
celery_app.conf.timezone = "UTC"

@celery_app.task(name="app.celery_app.scrape_task")
def scrape_task():
    from app.scraper import scrape_sync
    count = scrape_sync()
    return f"Scraped {count} cars"
