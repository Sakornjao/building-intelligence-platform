from statistics import mean, pstdev

from building_intelligence.models.schemas import (
    AnomalyDetectionRequest,
    AnomalyDetectionResponse,
    AnomalyScore,
)


def detect_anomalies(payload: AnomalyDetectionRequest) -> AnomalyDetectionResponse:
    values = [reading.value for reading in payload.readings]
    average = mean(values)
    deviation = pstdev(values) or 1.0

    anomalies = []
    for reading in payload.readings:
        z_score = abs((reading.value - average) / deviation)
        anomalies.append(
            AnomalyScore(
                asset_id=reading.asset_id,
                timestamp=reading.timestamp,
                score=round(z_score, 4),
                is_anomaly=z_score >= 3.0,
                reason="Value is more than 3 standard deviations from recent baseline"
                if z_score >= 3.0
                else "Value is within recent baseline",
            )
        )
    return AnomalyDetectionResponse(anomalies=anomalies)

