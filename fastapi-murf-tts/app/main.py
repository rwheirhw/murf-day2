from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import httpx
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(
    title="TTS API Server",
    description="A FastAPI server that provides text-to-speech functionality using Murf's TTS API",
    version="1.0.0"
)

# Request/Response models
class TTSRequest(BaseModel):
    text: str
    voice_id: Optional[str] = "en-US-ken"
    format: Optional[str] = "mp3"

class TTSResponse(BaseModel):
    audio_url: str
    message: str
    voice_id: str
    format: str

class ErrorResponse(BaseModel):
    error: str
    message: str
    details: Optional[dict] = None

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "TTS API Server",
        "documentation": "Visit /docs for interactive API documentation",
        "endpoints": {
            "POST /generate-speech": "Generate speech from text",
            "GET /voices": "Get available voices",
            "GET /docs": "Interactive API documentation"
        }
    }

@app.post("/generate-speech", response_model=TTSResponse)
async def generate_speech(request: TTSRequest):
    """
    Generate speech from text using Murf's TTS API
    
    - **text**: The text to convert to speech (required)
    - **voice_id**: Voice ID to use (optional, default: en-US-ken)
    - **format**: Audio format (optional, default: mp3)
    """
    try:
        # Validate required fields
        if not request.text.strip():
            raise HTTPException(
                status_code=400,
                detail={
                    "error": "Text is required",
                    "message": "Please provide non-empty text to convert to speech"
                }
            )

        # Check if API key is configured
        api_key = os.getenv("MURF_API_KEY")
        if not api_key:
            raise HTTPException(
                status_code=500,
                detail={
                    "error": "API key not configured",
                    "message": "MURF_API_KEY environment variable is not set"
                }
            )

        # Prepare request to Murf's API
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "text": request.text,
            "voice_id": request.voice_id,
            "format": request.format
        }

        # Call Murf's TTS API
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.murf.ai/v1/speech/generate",
                headers=headers,
                json=payload,
                timeout=30.0
            )

        if not response.is_success:
            try:
                error_data = response.json()
            except:
                error_data = {}
            
            raise HTTPException(
                status_code=response.status_code,
                detail={
                    "error": "Murf API error",
                    "message": error_data.get("message", f"HTTP {response.status_code}"),
                    "details": error_data
                }
            )

        result = response.json()
        
        return TTSResponse(
            audio_url=result.get("audio_url") or result.get("url", ""),
            message="Speech generated successfully",
            voice_id=request.voice_id,
            format=request.format
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Internal server error",
                "message": str(e)
            }
        )

@app.get("/voices")
async def get_voices():
    """
    Get list of available voices from Murf's API
    """
    try:
        # Check if API key is configured
        api_key = os.getenv("MURF_API_KEY")
        if not api_key:
            raise HTTPException(
                status_code=500,
                detail={
                    "error": "API key not configured",
                    "message": "MURF_API_KEY environment variable is not set"
                }
            )

        # Prepare request headers
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        # Call Murf's voices API
        async with httpx.AsyncClient() as client:
            response = await client.get(
                "https://api.murf.ai/v1/voices",
                headers=headers,
                timeout=30.0
            )

        if not response.is_success:
            try:
                error_data = response.json()
            except:
                error_data = {}
            
            raise HTTPException(
                status_code=response.status_code,
                detail={
                    "error": "Murf API error",
                    "message": error_data.get("message", f"HTTP {response.status_code}"),
                    "details": error_data
                }
            )

        return response.json()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Internal server error",
                "message": str(e)
            }
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)