import edge_tts
from fastapi import FastAPI, Query
from fastapi.responses import Response

app = FastAPI()

@app.get("/")
async def home():
    return {"status": "ok"}

@app.get("/tts")
async def tts(text: str = Query(...), voice: str = "hi-IN-SwaraNeural"):
    communicate = edge_tts.Communicate(text=text, voice=voice)
    audio_bytes = bytearray()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_bytes.extend(chunk["data"])
    return Response(content=bytes(audio_bytes), media_type="audio/mpeg")
