from app.services.assembly_service import transcribe_audio

transcript = transcribe_audio(
    "../uploads/record-1782457223978.wav"
)

print(transcript.text)

print()

for utterance in transcript.utterances:
    print(
        utterance.speaker,
        utterance.start,
        utterance.end,
        utterance.text
    )