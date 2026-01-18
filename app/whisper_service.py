from faster_whisper import WhisperModel
# from app.core.config import settings
from app.config import settings
# from config import settings

class AudioService:
    def __init__(self):
        # Optimized for CPU execution
        self.model = WhisperModel(
            settings.WHISPER_MODEL, 
            device="cpu", 
            compute_type="int8"
        )

    def transcribe(self, audio_path: str):
        segments, info = self.model.transcribe(audio_path, beam_size=5)
        text = " ".join([segment.text for segment in segments])
        return text