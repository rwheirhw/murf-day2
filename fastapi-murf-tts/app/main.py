from fastapi import FastAPI
from dotenv import load_dotenv
from app.api.tts import router as tts_router

# Load environment variables from .env file
load_dotenv()

app = FastAPI(
    title="TTS API Server",
    description="A FastAPI server that provides text-to-speech functionality using Murf's TTS API.",
    version="1.0.0",
)

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Welcome to the TTS API Server!",
        "documentation": "Visit /docs for the interactive API documentation.",
    }

# Include the TTS router
app.include_router(tts_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)