"""
Main FastAPI application file - Fixed for CPU (llama.cpp)
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
import psutil

# Import the initialized settings object directly from your config file
from app.config import settings
# Import your routers
from app.routers import ocr, asr, tts, chat, translate

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def get_system_ram_info():
    """Helper to monitor System RAM"""
    vm = psutil.virtual_memory()
    return {
        "total_gb": round(vm.total / (1024**3), 2),
        "available_gb": round(vm.available / (1024**3), 2),
        "percent_used": vm.percent
    }

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle management for CPU-based inference"""
    logger.info(f"--- Starting {settings.app_name} v{settings.app_version} (CPU Mode) ---")
    
    ram = get_system_ram_info()
    logger.info(f"System RAM: {ram['available_gb']}GB available of {ram['total_gb']}GB")

    # llama.cpp specific: We don't need to manually load weights into VRAM.
    # The llama.cpp server (Docker) or llama-cpp-python handles memory mapping.
    if settings.lazy_loading:
        logger.info("Lazy loading enabled.")
    else:
        logger.info("Pre-loading CPU models...")
        # If these methods exist in your router/service files, call them:
        # asr.get_asr_model().load() 
        pass

    yield
    logger.info("Shutting down application...")

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Refactored for CPU: llama.cpp server, Faster-Whisper CPU, and DeepSeek OCR",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect Routers
app.include_router(ocr.router, prefix="/ocr", tags=["OCR"])
app.include_router(asr.router, prefix="/asr", tags=["ASR"])
app.include_router(tts.router, prefix="/tts", tags=["TTS"])
app.include_router(chat.router, prefix="/chat", tags=["Chat"])
app.include_router(translate.router, prefix="/translate", tags=["Translate"])

@app.get("/", tags=["Health"])
async def root():
    return {
        "app": settings.app_name,
        "mode": "CPU (llama.cpp)",
        "status": "running"
    }

@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "system_ram": get_system_ram_info(),
        "device": "cpu"
    }