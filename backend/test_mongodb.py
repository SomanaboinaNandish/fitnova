from app.services.database_service import (
    save_analysis,
    get_all_analysis
)

analysis = {
    "overall_score": 95,
    "summary": "Excellent sales call."
}

conversation = """
Speaker A: Hello

Speaker B: Hi
"""

analysis_id = save_analysis(
    "uploads/test.wav",
    conversation,
    analysis
)

print("Saved ID:", analysis_id)

print()

print(get_all_analysis())