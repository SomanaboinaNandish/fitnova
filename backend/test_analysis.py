from app.services.analysis_service import analyze_audio

audio_path = r"../uploads/record-1783059831504.wav"

result = analyze_audio(audio_path)

print("=" * 60)
print("CONVERSATION")
print("=" * 60)

print(result["conversation"])

print()

print("=" * 60)
print("AI ANALYSIS")
print("=" * 60)

print(result["analysis"])