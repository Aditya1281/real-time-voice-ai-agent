from fastapi import FastAPI
from app.websocket.socket import router as ws_router

app = FastAPI()

app.include_router(ws_router)

@app.get("/")
async def root():
    return {
        "message": "Voice AI Agent Running"
    }