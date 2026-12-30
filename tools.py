
patients = {
    "101": {
        "name": "John",
        "age": 40,
        "blood_group": "O+"
    }
}

labs = {
    "101": "Blood Sugar: Normal"
}

medicineStock = {
    "Paracetamol": 120,
    "Insulin": 45
}


# 1. Get Patient Details
def getPatientDetails(patientId):
    return patients.get(patientId, "Patient Id Not Found")


# 2. Get Lab Results
def getLabResults(patientId):
    return labs.get(patientId, "No Lab Results Found")


# 3. Schedule Appointment
def scheduleAppointment(patientId, doctor):
    if patientId not in patients:
        return "Patient Id Not Found"

    return f"Appointment Scheduled with Dr. {doctor}"


# 4. Cancel Appointment
def cancelAppointment(patientId):
    if patientId not in patients:
        return "Patient Id Not Found"

    return "Appointment Cancelled"


# 5. Search Doctor
def searchDoctor(specialization):
    doctors = {
        "Cardiology": "Dr. Smith",
        "Neurology": "Dr. Adam",
        "General": "Dr. Brown"
    }

    specialization = specialization.strip().title()

    return doctors.get(specialization, "Doctors Not Found")


# 6. Check Medicine Stock
def checkMedicineStock(medicine):

    # Convert medicine name into title case
    medicine = medicine.strip().title()

    # Get medicine quantity
    quantity = medicineStock.get(medicine)

    if quantity is not None:

        if quantity > 0:
            return (
                f"{medicine} is Available. "
                f"Total Stock: {quantity}"
            )

        else:
            return (
                f"{medicine} is Out of Stock. "
                f"Available Quantity: 0"
            )

    return f"{medicine} Medicine Unavailable"
