import os
from celery import Celery
from config import settings

# RabbitMQ broker URL
broker_url = settings.CELERY_BROKER_URL
result_backend = settings.CELERY_RESULT_BACKEND

app = Celery(
    "app",
    broker=broker_url,
    backend=result_backend,
    include=["tasks"],
)


app.conf.update(
    task_serializer="json",
    accept_content=["json"],  # Ignore other content
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    result_expires=3600,
)

if __name__ == "__main__":
    app.start()