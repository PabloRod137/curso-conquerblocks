#Eres un gerente de proyectos y necesitas un programa para administrar
#las tareas y responsabilidades de tu equipo. Cada tarea tiene un nombre,
#una descripción y un responsable asignado. Implementa un programa en
#Python que utilice un diccionario para almacenar la información de las
#tareas. El programa debe permitir agregar nuevas tareas, asignar
#responsables a las tareas existentes, actualizar las descripciones de las
#tareas y mostrar la lista completa de tareas y responsables. 

#Crear dicionario de tareas
tareas = {}
#agregar tareas nuevas
tareas["tarea1"] =  {
    "nombre": "Diseñar la interfaz de usuario",
    "descripcion": "Crear una interfaz de usuario para la aplicación.",
    "responsable": "Ana"
}
tareas["tarea2"] = {
    "nombre": "Desarrollar la funcionalidad de inicio de sesión",
    "descripcion": "Implementar el sistema de autenticación de usuarios.",
    "responsable": "Luis"
}
tareas["tarea3"] = {
    "nombre": "Realizar pruebas de usabilidad",
    "descripcion": "Evaluar la experiencia del usuario con la aplicación.",
    "responsable": "María"
}   
#agregar responsables a las tareas existentes
tareas["tarea1"]["responsable"] = "Carlos"
#actualizar la descripcion de las tareas
tareas["tarea2"]["descripcion"] = "Implementar el sistema de autenticación de usuarios con OAuth."
#imprimir el registro de tareas
print("lista de tareas y responsables:")
for tarea, detalles in tareas.items():
    print("tarea", tarea)
    print("descripcion", detalles["descripcion"])
    print("responsable", detalles["responsable"])
    print()