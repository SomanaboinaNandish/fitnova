from app.services.diarization_service import diarize_audio

audio_path = "uploads/record-1783059831504.wav"

segments = diarize_audio(audio_path)

print("\n===== SPEAKER DIARIZATION =====\n")

for segment in segments:
    print(segment)