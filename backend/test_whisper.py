from app.services.transcription_service import transcribe_audio

audio_path = r"../uploads/record-1782457223978.wav"

print("Transcribing...\n")

transcript = transcribe_audio(audio_path)

print("=" * 50)
print("TRANSCRIPT")
print("=" * 50)
print(transcript)