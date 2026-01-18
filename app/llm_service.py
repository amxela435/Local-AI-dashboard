import httpx
# from app.core.config import settings
from app.config import settings
# from config import settings

class LLMService:
    def __init__(self):
        self.client = httpx.AsyncClient(base_url=settings.LLM_SERVER_URL, timeout=60.0)

    async def get_completion(self, prompt: str, system_prompt: str = "You are a helpful assistant."):
        payload = {
            "model": "gpt-3.5-turbo", # Dummy name used by llama.cpp server
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7
        }
        
        try:
            response = await self.client.post("/chat/completions", json=payload)
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except Exception as e:
            return f"LLM Error: {str(e)}"