#1. Crea un diccionario vacío llamado “mi_diccionario”.
mi_diccionario = {}
#2. Agrega un par clave-valor a "mi_diccionario" donde la clave sea "nombre" y el valor
#sea tu nombre.
mi_diccionario["nombre"] = "Pablo"
print(mi_diccionario)
#3. Accede e imprime el valor asociado con la clave "nombre" en “mi_diccionario".
print(mi_diccionario["nombre"])
#4. Verifica si la clave "edad" existe en "mi_diccionario". Imprime "True" si existe y "False"
#en caso contrario.
print("edad" in mi_diccionario)  # False
#5. Crea un diccionario llamado "estudiante" con los siguientes pares clave-valor:
#"nombre" con el nombre del alumno, "edad" con su edad y "materia" con su materia
#favorita.
dict_estudiante = {
    "nombre": "Pedro",
    "edad": 23,
    "materia": "Matemáticas"    
}
print(dict_estudiante)
#6. Actualiza el valor de la clave "edad" en el diccionario "estudiante" para reflejar la edad
#actual de tu amigo.
edad_actual = 24
dict_estudiante["edad"] = edad_actual
print(dict_estudiante)
#7. Elimina el par clave-valor con la clave "materia" del diccionario “estudiante".
del dict_estudiante["materia"]
print(dict_estudiante)
#8. Imprime todas las claves en el diccionario “estudiante".
for clave in dict_estudiante:
    print(clave)
#9. Crea un diccionario llamado "agenda" con tres entradas: "Juan" con el valor
#"1234567890", "Joana" con el valor "9876543210" y "Jimena" con el valor
#“5555555555”.
agenda = {
    "Juan": "1234567890",
    "Joana": "9876543210",
    "Jimena": "5555555555"
}   
print(agenda)
#10.Agrega una nueva entrada al diccionario "agenda" con la clave "Julio" y el valor
#“9998887777".
agenda["Julio"] = "9998887777"
print(agenda)
#11.Imprime el número de entradas (pares clave-valor) en el diccionario “agenda".
print(len(agenda))  
#12.Crea una lista llamada "claves" que contenga todas las claves del diccionario
#“agenda".
claves = list(agenda.keys())
print(claves)
#13.Verifica si la clave "Juan" existe en el diccionario "agenda". Imprime "True" si existe y
#"False" en caso contrario.
print("Juan" in agenda) 
#14.Elimina la entrada con la clave “Jimena”.
del agenda["Jimena"]
print(agenda)
#15.Utiliza un bucle for para iterar sobre todas las claves en el diccionario "agenda" e
#imprime cada par clave-valor en el formato "Nombre: Número”.
for nombre, numero in agenda.items():
    print(f"{nombre}: {numero}")

#16.Utiliza el método "get()" para obtener el valor asociado con la clave "Juan" en el
#diccionario "agenda". Si la clave no existe, imprime "Clave no encontrada”.
numero_juan = agenda.get("Juan", "Clave no encontrada")
print(numero_juan)  
#17.Borra todas las entradas del diccionario “agenda”
agenda.clear()
print(agenda)
#18.Crea una lista llamada "estudiantes" que contenga dos diccionarios. Cada diccionario 
#representa a un estudiante y tiene las claves "nombre" y "edad" con sus respectivos 
#valores. Recorre la lista e imprime el nombre y edad de cada estudiante.
estudiantes = [
    {"nombre": "Ana", "edad": 20},
    {"nombre": "Luis", "edad": 22}
]   
for estudiante in estudiantes:
    print(f"Nombre: {estudiante['nombre']}, Edad: {estudiante['edad']}")
#19.Agrega un nuevo estudiante a la lista "estudiantes" utilizando un diccionario con las 
#mismas claves "nombre" y "edad". Imprime la lista actualizada.
estudiantes.append({"nombre": "Carlos", "edad": 21})
print(estudiantes)
#20.Elimina el segundo estudiante de la lista "estudiantes". Imprime la lista actualizada.
estudiantes.pop(1)  # Elimina el segundo estudiante
print(estudiantes)
#21.Actualiza la edad del primer estudiante en la lista "estudiantes" a un nuevo valor. 
#Imprime la lista actualizada. 
estudiantes[0]["edad"] = 21
print(estudiantes)
#22. Crea un diccionario llamado "productos" que contenga dos entradas. Cada entrada 
#representa un producto y tiene a su vez las claves "nombre" y "precio" con sus 
#respectivos valores. Recorre el diccionario e imprime el nombre y precio de cada 
#producto.
productos = [
    {"nombre": "Laptop", "precio": 800},
    {"nombre": "Teléfono", "precio": 500}
]
for producto in productos:
    print(f"Nombre: {producto['nombre']}, Precio: {producto['precio']}")
#23. Agrega un nuevo producto al diccionario "productos" utilizando una nueva clave y 
#valor. Imprime el diccionario actualizado.
productos.append({"nombre": "Tablet", "precio": 300})
print(productos)
# 24.Crea un diccionario llamado "equipos" que contenga tres entradas. Cada entrada 
#representa un equipo deportivo y tiene las claves "nombre" y "jugadores" con sus 
#respectivos valores. Los valores de "jugadores" deben ser listas con los nombres de 
#los jugadores. Recorre el diccionario e imprime el nombre del equipo y la lista de 
#jugadores. 
equipos = {
    "Equipo A": {"nombre": "Equipo A", "jugadores": ["Jugador 1", "Jugador 2", "Jugador 3"]},
    "Equipo B": {"nombre": "Equipo B", "jugadores": ["Jugador 4", "Jugador 5", "Jugador 6"]},
    "Equipo C": {"nombre": "Equipo C", "jugadores": ["Jugador 7", "Jugador 8", "Jugador 9"]}
}
for equipo, info in equipos.items():
    print(f"Equipo: {info['nombre']}, Jugadores: {', '.join(info['jugadores'])}")

#25.Agrega un nuevo equipo al diccionario "equipos" utilizando una nueva clave y valor. 
#La lista de jugadores debe contener al menos tres nombres. Imprime el diccionario 
#actualizado.
equipos["Equipo D"] = {"nombre": "Equipo D", "jugadores": ["Jugador 10", "Jugador 11", "Jugador 12"]}
print(equipos)
# 26.Actualiza la lista de jugadores de uno de los equipos existentes en el diccionario 
#"equipos". Agrega un nuevo jugador a la lista. Imprime el diccionario actualizado.
equipos["Equipo A"]["jugadores"].append("Jugador 13")
print(equipos)