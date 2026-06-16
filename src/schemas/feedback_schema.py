from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class FeedbackRequest(BaseModel):
    feedbacks: list[str] = Field(..., min_length=1)
    context: str = Field(..., min_length=1)

    @field_validator("feedbacks")
    @classmethod
    def feedbacks_not_empty(cls, v: list[str]) -> list[str]:
        for feedback in v:
            if not feedback.strip():
                raise ValueError("each feedback must be a non-empty string")
        return v


class Insight(BaseModel):
    issue: str
    severity: int = Field(..., ge=1, le=10)
    evidence: str


class AnalysisData(BaseModel):
    sentiment_summary: str
    top_insights: list[Insight]
    strategic_recommendation: str


class AnalysisResponse(BaseModel):
    request_id: UUID
    data: AnalysisData
