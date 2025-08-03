from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import Optional
from app.utils.murf_client import MurfClient, get_murf_client
import httpx

router = APIRouter()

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

@router.post(
    "/generate-speech",
    response_model=TTSResponse,
    tags=["TTS"],
    summary="Generate speech from text",
    description="Takes a text string and returns a URL to the generated audio file.",
)
async def generate_speech(
    request: TTSRequest,
    client: MurfClient = Depends(get_murf_client)
):
    if not request.text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "Text is required", "message": "Please provide non-empty text to convert to speech."}
        )

    try:
        result = await client.generate_speech(request.text, request.voice_id, request.format)
        audio_url = result.get("audio_url") or result.get("url", "")

        if not audio_url:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail={"error": "Audio URL not found in Murf's API response."}
            )

        return TTSResponse(
            audio_url=audio_url,
            message="Speech generated successfully",
            voice_id=request.voice_id,
            format=request.format
        )
    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code,
            detail={"error": "Murf API error", "message": str(e)}
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "An unexpected error occurred.", "message": str(e)}
        )

@router.get(
    "/voices",
    tags=["TTS"],
    summary="Get available voices",
    description="Retrieves a list of available voices from Murf's API.",
)
async def get_voices(client: MurfClient = Depends(get_murf_client)):
    try:
        return await client.get_voices()
    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code,
            detail={"error": "Murf API error", "message": str(e)}
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "An unexpected error occurred.", "message": str(e)}
        )
