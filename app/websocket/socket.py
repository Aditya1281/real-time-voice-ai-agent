from fastapi import APIRouter, WebSocket
import json

from app.services.language_detection import (
    detect_language
)

from app.agents.orchestrator import (
    process_user_message
)

from app.agents.tools import (
    execute_tool
)

from app.memory.redis_memory import (
    save_session
)

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    while True:

        data = await websocket.receive_text()

        language = detect_language(data)

        response = process_user_message(data)

        intent_data = json.loads(response)

        tool_result = execute_tool(intent_data)

        session_data = {
            "language": language,
            "intent": intent_data.get("intent")
        }

        save_session(
            "session_1",
            session_data
        )

        final_response = {
            "language": language,
            "tool_result": tool_result
        }

        await websocket.send_text(
            json.dumps(final_response)
        )