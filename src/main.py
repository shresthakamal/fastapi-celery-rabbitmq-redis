import os

from fastapi import FastAPI

from api import tasks_router

from config import settings

app = FastAPI(
    title="learn-rabbitmq",
    description="FastAPI + RabbitMQ + Celery learning project",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

app.include_router(tasks_router, prefix="/api")

print(f"CELERY_BROKER_URL: {settings.CELERY_BROKER_URL}")
print(f"CELERY_RESULT_BACKEND: {settings.CELERY_RESULT_BACKEND}")


@app.get("/health")
def get_health() -> dict[str, str]:
    return {"status": "ok"}
