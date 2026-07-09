# import os
# import whisper

# # Add FFmpeg to PATH
# os.environ["PATH"] += os.pathsep + r"C:\Users\nandi\Desktop\ffmpeg-8.1.2-essentials_build\bin"

# # Load Whisper model once
# model = whisper.load_model("base")


# def transcribe_audio(file_path: str):
#     """
#     Convert speech in an audio file to text.
#     """

#     if not os.path.exists(file_path):
#         raise FileNotFoundError(f"Audio file not found: {file_path}")

#     result = model.transcribe(file_path)

#     return result["text"]

import os
import whisper

os.environ["PATH"] += os.pathsep + r"C:\Users\nandi\Desktop\ffmpeg-8.1.2-essentials_build\bin"

model = whisper.load_model("base")

def transcribe_audio(file_path: str):
    result = model.transcribe(
        file_path,
        verbose=True
    )

    print("Detected language:", result["language"])

    return result["text"]