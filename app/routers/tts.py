from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import uuid
from app.tts_service import TTSService

router = APIRouter()
tts_service = TTSService()

class TTSRequest(BaseModel):
    text: str

@router.post("/synthesize")
async def synthesize(request: TTSRequest):
    if not request.text:
        raise HTTPException(status_code=400, detail="Text is required")

    # Generate a unique filename
    filename = f"{uuid.uuid4()}.wav"
    output_dir = "./outputs/audio"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, filename)

    try:
        tts_service.synthesize(request.text, file_path)
        return FileResponse(
            path=file_path, 
            media_type="audio/wav", 
            filename="speech.wav"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))