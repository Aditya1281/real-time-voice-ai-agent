appointments = []

available_slots = [
    "10:00 AM",
    "11:00 AM",
    "2:00 PM",
    "4:00 PM"
]

def check_availability(slot):

    if slot in available_slots:

        for appointment in appointments:

            if appointment["slot"] == slot:
                return False

        return True

    return False


def book_appointment(patient, doctor, slot):

    if check_availability(slot):

        appointment = {
            "patient": patient,
            "doctor": doctor,
            "slot": slot
        }

        appointments.append(appointment)

        return {
            "status": "confirmed",
            "appointment": appointment
        }

    else:

        return {
            "status": "failed",
            "message": "Slot unavailable",
            "alternatives": available_slots
        }