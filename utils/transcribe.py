

import os
from faster_whisper import WhisperModel

model = WhisperModel("tiny.en", compute_type="int8")

def transcribe_audio(audio_path: str) -> str:
    try:
        segments, _ = model.transcribe(audio_path, beam_size=1)
        full_text = " ".join(segment.text.strip() for segment in segments).strip()
        return full_text
    except Exception as e:
        return f"Transcription failed: {str(e)}"
