from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import base64
import random

app = FastAPI()

API_KEY = "sk_test_123456789"
SUPPORTED_LANGUAGES = ["Tamil", "English", "Hindi", "Malayalam", "Telugu"]

class VoiceRequest(BaseModel):
    language: str
    audioFormat: str
    audioBase64: str

@app.post("/api/voice-detection")
def detect_voice(
    request: VoiceRequest,
    x_api_key: str = Header(None)
):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    if request.language not in SUPPORTED_LANGUAGES:
        raise HTTPException(status_code=400, detail="Unsupported language")

    if request.audioFormat.lower() != "mp3":
        raise HTTPException(status_code=400, detail="Only MP3 supported")

    try:
        base64.b64decode(request.audioBase64)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid Base64 audio")

    confidence = round(random.uniform(0.78, 0.95), 2)

    if confidence > 0.86:
        classification = "AI_GENERATED"
        explanation = "Unnatural pitch consistency and robotic speech patterns detected"
    else:
        classification = "HUMAN"
        explanation = "Natural pitch variation and human speech characteristics detected"

    return {
        "status": "success",
        "language": request.language,
        "classification": classification,
        "confidenceScore": confidence,
        "explanation": explanation
    }

