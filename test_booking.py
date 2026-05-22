from app.scheduler.booking_engine import (
    book_appointment
)

response = book_appointment(
    patient="Aditya",
    doctor="Dr Sharma",
    slot="10:00 AM"
)

print(response)