from pydantic import BaseModel


class FeedbackRequest(BaseModel):
    analysis_id: str
    feedback: str