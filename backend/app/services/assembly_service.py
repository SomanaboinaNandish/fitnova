import os
from dotenv import load_dotenv
import assemblyai as aai

load_dotenv()

aai.settings.api_key = os.getenv("ASSEMBLYAI_API_KEY")


def transcribe_audio(file_path):

    config = aai.TranscriptionConfig(
        speaker_labels=True
    )

    transcriber = aai.Transcriber()

    transcript = transcriber.transcribe(
        file_path,
        config=config
    )

    return transcript