from datetime import UTC, datetime

from fastapi.testclient import TestClient

from building_intelligence.main import app

client = TestClient(app)


def test_root() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["docs"] == "/docs"


def test_health() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_ingest_rejects_out_of_range_reading() -> None:
    response = client.post(
        "/api/v1/ingest",
        json={
            "source": "rest_api",
            "readings": [
                {
                    "asset_id": "AHU-01",
                    "sensor_type": "temperature",
                    "timestamp": datetime(2026, 6, 21, tzinfo=UTC).isoformat(),
                    "value": 500,
                    "unit": "C",
                }
            ],
        },
    )

    assert response.status_code == 200
    assert response.json()["accepted_count"] == 0
    assert response.json()["rejected_count"] == 1


def test_detect_anomaly_endpoint() -> None:
    readings = [
        {
            "asset_id": "METER-01",
            "sensor_type": "energy_consumption",
            "timestamp": datetime(2026, 6, 21, hour=index, tzinfo=UTC).isoformat(),
            "value": value,
            "unit": "kWh",
        }
        for index, value in enumerate([10, 11, 10, 12, 100])
    ]

    response = client.post("/api/v1/detect-anomaly", json={"readings": readings})

    assert response.status_code == 200
    assert len(response.json()["anomalies"]) == 5
