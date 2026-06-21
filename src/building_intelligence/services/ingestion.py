from building_intelligence.models.schemas import DataSource, SensorReading


def ingest_readings(source: DataSource, readings: list[SensorReading]) -> int:
    """Persist readings to the time-series store.

    The current implementation is intentionally small for local development. The InfluxDB
    adapter can replace this function body without changing the API contract.
    """
    _ = source
    return len(readings)

