import os
import uuid
import edge_tts
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("outputs", exist_ok=True)


class TTSRequest(BaseModel):
    text: str
    voice: str = "th-TH-NiwatNeural"
    rate: str = "+0%"


@app.get("/")
async def home():
    return FileResponse("index.html", media_type="text/html")


@app.post("/generate")
async def generate_speech(req: TTSRequest):
    filename = f"outputs/{uuid.uuid4()}.mp3"
    communicate = edge_tts.Communicate(req.text, req.voice, rate=req.rate)
    await communicate.save(filename)
    return FileResponse(filename, media_type="audio/mpeg", filename="voice.mp3")