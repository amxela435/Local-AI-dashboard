'''
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.llm_service import LLMService

router = APIRouter()
llm_service = LLMService()

class ChatRequest(BaseModel):
    prompt: str
    system_prompt: str = "You are a helpful AI assistant."

@router.post("/simple")
async def chat_completion(request: ChatRequest):
    try:
        response = await llm_service.get_completion(
            request.prompt, 
            request.system_prompt
        )
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
'''

import json
import requests
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

router = APIRouter()

class ChatRequest(BaseModel):
    prompt: str
    system_prompt: str = "You are a technical assistant."
    stream: bool = False

@router.post("/simple")
async def chat_simple(request: ChatRequest):
    # This is the URL of your llama.cpp server
    llama_url = "http://localhost:8080/completion" 
    
    payload = {
        "prompt": f"{request.system_prompt}\n\nHuman: {request.prompt}\n\nAssistant:",
        "stream": True, # Always tell llama.cpp to stream
        "n_predict": 512
    }

    def generate():
        # Connect to llama.cpp with streaming enabled
        with requests.post(llama_url, json=payload, stream=True) as r:
            for line in r.iter_lines():
                if line:
                    decoded_line = line.decode('utf-8')
                    # llama.cpp sends 'data: {"content": "..."}'
                    if decoded_line.startswith("data: "):
                        try:
                            data = json.loads(decoded_line[6:])
                            content = data.get("content", "")
                            # We send it back to our frontend in a simple format
                            yield f"data: {json.dumps({'response': content})}\n\n"
                        except:
                            continue

    return StreamingResponse(generate(), media_type="text/event-stream")