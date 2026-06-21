from collections import Counter
from dataclasses import dataclass

from building_intelligence.models.schemas import SensorReading, SensorType

RANGES_BY_SENSOR_TYPE: dict[SensorType, tuple[float, float]] = {
    SensorType.temperature: (-20.0, 60.0),
    SensorType.humidity: (0.0, 100.0),
    SensorType.co2: (250.0, 5000.0),
    SensorType.energy_consumption: (0.0, 1_000_000.0),
    SensorType.occupancy: (0.0, 100_000.0),
}


@dataclass(frozen=True)
class QualityReport:
    valid_readings: list[SensorReading]
    rejected_readings: list[SensorReading]
    issues: list[str]


def validate_sensor_readings(readings: list[SensorReading]) -> QualityReport:
    issues: list[str] = []
    rejected_indexes: set[int] = set()

    keys = [(reading.asset_id, reading.sensor_type, reading.timestamp) for reading in readings]
    duplicates = {key for key, count in Counter(keys).items() if count > 1}

    for index, reading in enumerate(readings):
        if (reading.asset_id, reading.sensor_type, reading.timestamp) in duplicates:
            rejected_indexes.add(index)
            issues.append(
                f"Duplicate reading for {reading.asset_id} "
                f"at {reading.timestamp.isoformat()}"
            )
            continue

        allowed_range = RANGES_BY_SENSOR_TYPE.get(reading.sensor_type)
        if allowed_range is None:
            continue

        minimum, maximum = allowed_range
        if reading.value < minimum or reading.value > maximum:
            rejected_indexes.add(index)
            issues.append(
                f"{reading.sensor_type} value {reading.value} "
                f"for {reading.asset_id} is out of range"
            )

    valid = [reading for index, reading in enumerate(readings) if index not in rejected_indexes]
    rejected = [reading for index, reading in enumerate(readings) if index in rejected_indexes]
    return QualityReport(valid_readings=valid, rejected_readings=rejected, issues=issues)
