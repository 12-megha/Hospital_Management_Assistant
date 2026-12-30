from tools import *
class MCPServer:
    def findAndExecuteTool(self, tool, arguments):

        if tool == "getPatientDetails":
            return getPatientDetails(arguments["patientId"])

        elif tool == "getLabResults":
            return getLabResults(arguments["patientId"])

        elif tool == "scheduleAppointment":
            return scheduleAppointment(arguments["patientId"], arguments["doctor"])

        elif tool == "cancelAppointment":
            return cancelAppointment(arguments["patientId"])

        elif tool == "searchDoctor":
            return searchDoctor(arguments["specilization"])

        elif tool == "checkMedicineStock":
            return checkMedicineStock(arguments["medicine"])

        return "Unknown Source Tool"