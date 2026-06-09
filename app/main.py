import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.vapi_tools import router as vapi_router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=f"{settings.RESTAURANT_NAME} AI Voice Assistant Backend",
    description="Backend custom tools webhook endpoint for Vapi voice agents.",
    version="1.0.0"
)

# Enable CORS for local testing and debugging
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Vapi routing
app.include_router(vapi_router)

@app.get("/")
async def root():
    """
    Health check endpoint.
    """
    return {
        "status": "online",
        "restaurant": settings.RESTAURANT_NAME,
        "mode": "vapi-tools-active"
    }

@app.on_event("startup")
async def startup_event():
    logger.info(f"Starting assistant backend for {settings.RESTAURANT_NAME}...")
    # Trigger environment verification
    settings.validate_keys()
