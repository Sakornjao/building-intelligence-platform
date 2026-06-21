from fastapi import APIRouter

from building_intelligence.models.schemas import IngestionRequest, IngestionResponse
from building_intelligence.services.data_quality import validate_sensor_readings
from building_intelligence.services.ingestion import ingest_readings

router = APIRouter()


@router.post("/ingest", response_model=IngestionResponse)
def ingest(payload: IngestionRequest) -> IngestionResponse:
    quality_report = validate_sensor_readings(payload.readings)
    accepted = ingest_readings(payload.source, quality_report.valid_readings)
    return IngestionResponse(
        accepted_count=accepted,
        rejected_count=len(quality_report.rejected_readings),
        issues=quality_report.issues,
    )

