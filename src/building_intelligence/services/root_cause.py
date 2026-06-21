from building_intelligence.models.schemas import RootCauseRequest, RootCauseResponse, SensorType


def analyze_root_cause(payload: RootCauseRequest) -> RootCauseResponse:
    sensor_types = {reading.sensor_type for reading in payload.context_readings}
    causes = ["Insufficient historical context for high-confidence diagnosis"]
    actions = ["Review recent trend data and inspect the asset manually"]

    if SensorType.co2 in sensor_types or SensorType.occupancy in sensor_types:
        causes.append("High occupancy may be increasing load")
        actions.append("Compare occupancy schedule with HVAC setpoints")
    if SensorType.temperature in sensor_types:
        causes.append("Temperature deviation may indicate setpoint or airflow issue")
        actions.append("Check thermostat calibration and air filter condition")
    if SensorType.energy_consumption in sensor_types:
        causes.append("Abnormal energy consumption may indicate equipment degradation")
        actions.append("Schedule maintenance inspection for the affected equipment")

    return RootCauseResponse(
        asset_id=payload.asset_id,
        probable_causes=causes,
        recommended_actions=actions,
    )

