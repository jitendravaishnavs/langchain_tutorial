from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.chain import stream_response
from app.config import settings

app = FastAPI(title="LangChain Streaming Chat")

STATIC_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/chat")
async def chat(req: ChatRequest):
    return StreamingResponse(
        stream_response(req.message),
        media_type="text/plain",
    )


@app.get("/health")
def health():
    return {"status": "ok", "model": settings.LLM_MODEL}
