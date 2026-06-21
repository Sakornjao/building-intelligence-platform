from fastapi import APIRouter

from building_intelligence.api.v1.routes import analytics, ingestion

router = APIRouter()
router.include_router(ingestion.router, tags=["ingestion"])
router.include_router(analytics.router, tags=["analytics"])

