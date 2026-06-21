from building_intelligence.models.schemas import CopilotRequest, CopilotResponse


def answer_question(payload: CopilotRequest) -> CopilotResponse:
    asset_context = f" for {payload.asset_id}" if payload.asset_id else ""
    return CopilotResponse(
        answer=(
            f"I can analyze building telemetry{asset_context}, but this development "
            "stub is not connected to live data yet."
        ),
        confidence_score=0.25,
        data_sources=["local_api_stub"],
    )

