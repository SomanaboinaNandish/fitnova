from fastapi import APIRouter, Depends

from app.dependencies import get_current_user
from app.models.feedback import FeedbackRequest
from app.services.feedback_service import save_feedback

router = APIRouter(
    prefix="/api",
    tags=["Feedback"],
)


@router.post("/feedback")
def submit_feedback(
    data: FeedbackRequest,
    current_user=Depends(get_current_user),
):

    feedback_id = save_feedback(
        analysis_id=data.analysis_id,
        user_email=current_user["email"],
        feedback=data.feedback,
    )

    return {
        "message": "Feedback submitted successfully",
        "feedback_id": feedback_id,
    }