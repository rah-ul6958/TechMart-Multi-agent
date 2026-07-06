from fastapi import APIRouter, Depends
from backend.database.repositories import AnalyticsRepository
from backend.auth import require_auth

router = APIRouter()


@router.get("/dashboard")
async def analytics_dashboard(user: dict = Depends(require_auth)):
    stats = await AnalyticsRepository.get_dashboard_stats()
    return stats
