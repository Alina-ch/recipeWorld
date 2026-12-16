"""Роутеры API.

Здесь собираются отдельные модули маршрутов (auth, recipes, ingredients
и т.д.) в единый ``api_router``.
"""

from fastapi import APIRouter

api_router = APIRouter()


@api_router.get("/health", tags=["service"])
def health_check() -> dict[str, str]:
    """Проверка работоспособности сервиса."""
    return {"status": "ok"}
