from building_intelligence.models.schemas import (
    EnergyPredictionRequest,
    EnergyPredictionResponse,
    SensorType,
)


def predict_energy(payload: EnergyPredictionRequest) -> EnergyPredictionResponse:
    energy_values = [
        reading.value
        for reading in payload.recent_readings
        if reading.sensor_type == SensorType.energy_consumption
    ]
    baseline = sum(energy_values) / len(energy_values) if energy_values else 0.0
    return EnergyPredictionResponse(
        asset_id=payload.asset_id,
        horizon_hours=payload.horizon_hours,
        predicted_energy_consumption=round(baseline * payload.horizon_hours, 3),
        confidence_score=0.5 if energy_values else 0.1,
    )

