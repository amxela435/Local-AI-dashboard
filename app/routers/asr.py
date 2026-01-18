from fastapi import APIRouter, UploadFile, File, HTTPException
from app.whisper_service import AudioService
import os

router = APIRouter()
audio_service = AudioService()

@router.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    # Save temp file
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        buffer.write(await file.read())
    
    try:
        text = audio_service.transcribe(temp_path)
        return {"text": text}
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)