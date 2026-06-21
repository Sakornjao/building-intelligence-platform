import pandas as pd

from building_intelligence.models.schemas import SensorReading


def build_time_features(readings: list[SensorReading]) -> pd.DataFrame:
    rows = [
        {
            "asset_id": reading.asset_id,
            "sensor_type": reading.sensor_type.value,
            "timestamp": reading.timestamp,
            "value": reading.value,
        }
        for reading in readings
    ]
    frame = pd.DataFrame(rows)
    if frame.empty:
        return frame

    frame = frame.sort_values(["asset_id", "sensor_type", "timestamp"])
    frame["hour_of_day"] = frame["timestamp"].dt.hour
    frame["day_of_week"] = frame["timestamp"].dt.dayofweek
    frame["is_weekend"] = frame["day_of_week"].isin([5, 6])
    frame["rolling_average"] = frame.groupby(["asset_id", "sensor_type"])["value"].transform(
        lambda series: series.rolling(window=3, min_periods=1).mean()
    )
    frame["rolling_stddev"] = frame.groupby(["asset_id", "sensor_type"])["value"].transform(
        lambda series: series.rolling(window=3, min_periods=1).std().fillna(0.0)
    )
    return frame

