import json

def process_user_message(message: str):

    message = message.lower()

    if "book" in message:

        response = {
            "intent": "book",
            "doctor": "cardiologist",
            "date": "tomorrow"
        }

    elif "cancel" in message:

        response = {
            "intent": "cancel"
        }

    elif "reschedule" in message:

        response = {
            "intent": "reschedule"
        }

    else:

        response = {
            "intent": "unknown"
        }

    return json.dumps(response, indent=2)