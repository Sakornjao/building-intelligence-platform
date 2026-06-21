from fastapi import APIRouter

from building_intelligence.models.schemas import (
    AnomalyDetectionRequest,
    AnomalyDetectionResponse,
    CopilotRequest,
    CopilotResponse,
    EnergyPredictionRequest,
    EnergyPredictionResponse,
    RootCauseRequest,
    RootCauseResponse,
)
from building_intelligence.services.anomaly import detect_anomalies
from building_intelligence.services.copilot import answer_question
from building_intelligence.services.forecasting import predict_energy
from building_intelligence.services.root_cause import analyze_root_cause

router = APIRouter()


@router.post("/predict-energy", response_model=EnergyPredictionResponse)
def predict_energy_endpoint(payload: EnergyPredictionRequest) -> EnergyPredictionResponse:
    return predict_energy(payload)


@router.post("/detect-anomaly", response_model=AnomalyDetectionResponse)
def detect_anomaly_endpoint(payload: AnomalyDetectionRequest) -> AnomalyDetectionResponse:
    return detect_anomalies(payload)


@router.post("/root-cause", response_model=RootCauseResponse)
def root_cause_endpoint(payload: RootCauseRequest) -> RootCauseResponse:
    return analyze_root_cause(payload)


@router.post("/copilot", response_model=CopilotResponse)
def copilot_endpoint(payload: CopilotRequest) -> CopilotResponse:
    return answer_question(payload)

