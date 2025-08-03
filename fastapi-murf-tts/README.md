# FastAPI Murf TTS

This project is a FastAPI application that provides a text-to-speech (TTS) service using Murf's REST API. It allows users to send text input and receive a URL to the generated audio file.

## Project Structure

```
fastapi-murf-tts
├── app
│   ├── main.py          # Entry point of the FastAPI application
│   ├── api
│   │   └── tts.py      # API endpoint for text-to-speech conversion
│   └── utils
│       └── murf_client.py # Client for interacting with Murf's TTS API
├── .env                 # Environment variables (API keys)
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd fastapi-murf-tts
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory and add your Murf API key:
   ```
   MURF_API_KEY=your_api_key_here
   ```

## Usage

To run the FastAPI application, execute the following command:

```bash
uvicorn app.main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

## API Endpoints

### POST /tts

This endpoint accepts text input and returns a URL to the generated audio file.

**Request:**
- Body: JSON object containing the text to convert.
  ```json
  {
    "text": "Hello, this is a test."
  }
  ```

**Response:**
- Returns a JSON object with the URL of the generated audio file.
  ```json
  {
    "audio_url": "http://example.com/audio/file.mp3"
  }
  ```

## License

This project is licensed under the MIT License. See the LICENSE file for more details.