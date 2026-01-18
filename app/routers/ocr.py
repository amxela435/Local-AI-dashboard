from fastapi import APIRouter, UploadFile, File, HTTPException
import easyocr
import numpy as np
import cv2

router = APIRouter()

# Initialize the Reader (this will download the model weights on first use)
# 'en' and 'ru' for English and Russian support
reader = easyocr.Reader(['en', 'ru'], gpu=False)

@router.post("/extract-text")
async def extract_text(file: UploadFile = File(...)):
    try:
        # 1. Read the uploaded image
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if img is None:
            raise HTTPException(status_code=400, detail="Invalid image file")

        # 2. Perform OCR (uses CPU)
        results = reader.readtext(img, detail=0) # detail=0 returns just text
        
        return {
            "text": " ".join(results),
            "count": len(results),
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))