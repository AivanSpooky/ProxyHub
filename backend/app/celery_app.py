from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "proxyhub",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.task_default_queue = "proxyhub"
celery_app.conf.imports = ["app.tasks.email_tasks"]
