from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "FastAPI AI Engine"
    app_version: str = "0.0.1"
    device: str = "cpu"
    lazy_loading: bool = True
    
    # llama.cpp server configuration
    LLM_SERVER_URL: str = "http://localhost:8080/v1"
    
    # Whisper settings
    WHISPER_MODEL: str = "base"
    
    class Config:
        env_file = ".env"

# This creates the object that main.py imports
settings = Settings()