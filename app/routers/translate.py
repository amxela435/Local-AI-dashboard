from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.translation_service import TranslationService

router = APIRouter()
translator = TranslationService()

class TranslateRequest(BaseModel):
    text: str
    src_lang: str = "eng_Latn"  # Default: English
    tgt_lang: str = "rus_Cyrl"  # Default: Russian

@router.post("/")
async def translate_text(request: TranslateRequest):
    try:
        translated = translator.translate(
            request.text, 
            request.src_lang, 
            request.tgt_lang
        )
        return {"translated_text": translated}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))