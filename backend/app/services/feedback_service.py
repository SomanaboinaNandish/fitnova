from datetime import datetime

from app.database.mongodb import feedback_collection


def save_feedback(
    analysis_id: str,
    user_email: str,
    feedback: str,
):

    document = {
        "analysis_id": analysis_id,
        "user_email": user_email,
        "feedback": feedback,
        "status": "Pending",
        "created_at": datetime.utcnow(),
    }

    result = feedback_collection.insert_one(document)

    return str(result.inserted_id)