from datetime import datetime
from bson import ObjectId

from app.database.mongodb import sales_collection


# Save Analysis
def save_analysis(user_email, audio_path, conversation, analysis):

    document = {
        "user_email": user_email,
        "audio_path": audio_path,
        "conversation": conversation,
        "analysis": analysis,
        "created_at": datetime.utcnow()
    }

    result = sales_collection.insert_one(document)

    return str(result.inserted_id)


# Get Single Analysis
def get_analysis(analysis_id, user_email):

    document = sales_collection.find_one(
        {
            "_id": ObjectId(analysis_id),
            "user_email": user_email
        }
    )

    if document:
        document["_id"] = str(document["_id"])

    return document


# Get Logged-in User History
def get_all_analysis(user_email):

    documents = []

    cursor = sales_collection.find(
        {
            "user_email": user_email
        }
    ).sort("created_at", -1)

    for doc in cursor:

        doc["_id"] = str(doc["_id"])

        documents.append(doc)

    return documents


# Delete Analysis
def delete_analysis(analysis_id, user_email):

    result = sales_collection.delete_one(
        {
            "_id": ObjectId(analysis_id),
            "user_email": user_email
        }
    )

    return result.deleted_count > 0