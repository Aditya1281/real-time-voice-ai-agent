from app.scheduler.booking_engine import (
    book_appointment
)

def execute_tool(intent_data):

    intent = intent_data.get("intent")

    if intent == "book":

        result = book_appointment(
            patient="Aditya",
            doctor="Dr Sharma",
            slot="10:00 AM"
        )

        return result

    return {
        "status": "unknown_intent"
    }