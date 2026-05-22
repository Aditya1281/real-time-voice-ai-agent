from app.memory.redis_memory import (
    save_session,
    get_session
)

session_data = {
    "language": "hi",
    "intent": "booking",
    "doctor": "Dr Sharma"
}

save_session(
    "session_1",
    session_data
)

result = get_session("session_1")

print(result)