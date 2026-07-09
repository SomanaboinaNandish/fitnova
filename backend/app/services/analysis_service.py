from app.services.assembly_service import transcribe_audio
from app.services.gemini_service import analyze_sales_call


def build_conversation(transcript):
    """
    Convert AssemblyAI transcript into a speaker-labelled conversation.
    """

    conversation = ""

    for utterance in transcript.utterances:
        conversation += (
            f"Speaker {utterance.speaker}: {utterance.text}\n"
        )

    return conversation


def analyze_audio(audio_path):
    """
    Complete AI Pipeline

    Audio
        ↓
    AssemblyAI
        ↓
    Transcript
        ↓
    Gemini
        ↓
    JSON Analysis
    """

    # Step 1 - Transcribe + Speaker Diarization
    transcript = transcribe_audio(audio_path)

    # Step 2 - Build conversation
    conversation = build_conversation(transcript)

    # Step 3 - Gemini Analysis
    analysis = analyze_sales_call(conversation)

    return {
        "conversation": conversation,
        "analysis": analysis
    }