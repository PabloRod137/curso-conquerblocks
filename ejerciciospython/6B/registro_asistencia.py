#crear un dicicionario para almacenar el registro de asistencia con alumnos y fechas
estudiantes = {}
#resgistyrar las asistencias de los estudiantes
estudiantes["Juan"] = {
    "fecha": "2023-10-01",
    "asistencia": True
}   
estudiantes["Ana"] = {
    "fecha": "2023-10-01",
    "asistencia": False
}
estudiantes["Luis"] = {
    "fecha": "2023-10-01",
    "asistencia": True
}
#agregar n uevas fechas de asistencia a estudiantes
estudiantes["Juan"]["fecha"] = "2023-10-02"
estudiantes["Ana"]["fecha"] = "2023-10-02"
estudiantes["Luis"]["fecha"] = "2023-10-02"
estudiantes["Juan"]["asistencia"] = False
estudiantes["Ana"]["asistencia"] = True
estudiantes["Luis"]["asistencia"] = True
for estudiante, detalles in estudiantes.items():
    print(f"Estudiante: {estudiante}, Fecha: {detalles['fecha']}, Asistencia: {'Presente' if detalles['asistencia'] else 'Ausente'}")

