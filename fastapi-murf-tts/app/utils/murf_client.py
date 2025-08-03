import httpx
import os
from typing import Optional

class MurfClient:
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("API key cannot be empty")
        self.api_key = api_key
        self.base_url = "https://api.murf.ai/v1"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    async def generate_speech(self, text: str, voice_id: str, format: str) -> dict:
        """Calls Murf's API to generate speech."""
        payload = {
            "text": text,
            "voice_id": voice_id,
            "format": format
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/speech/generate",
                headers=self.headers,
                json=payload,
                timeout=30.0
            )
        response.raise_for_status()
        return response.json()

    async def get_voices(self) -> dict:
        """Calls Murf's API to get available voices."""
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/voices",
                headers=self.headers,
                timeout=30.0
            )
        response.raise_for_status()
        return response.json()

def get_murf_client() -> MurfClient:
    api_key = os.getenv("MURF_API_KEY")
    if not api_key or "your_murf_api_key_here" in api_key:
        raise RuntimeError("MURF_API_KEY environment variable is not set or is a placeholder.")
    return MurfClient(api_key=api_key)
