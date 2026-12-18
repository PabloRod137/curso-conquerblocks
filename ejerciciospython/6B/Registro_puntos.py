#base de datos con puntos
registro_puntos = {}
continuar = True
#seguimiento de los puntos actualizados
while continuar:
    #pedir nombre del jugador
    nombre = input("Introduce el nombre del jugador o 'salir' para terminar: ")
    if nombre.lower() == 'salir':
        continuar = False
        break
    else:
        puntuaje = int(input("Introduce los puntos del jugador: "))
        registro_puntos[nombre] = puntuaje

    print(registro_puntos)

    #obtener el jugador con más puntos
    jugador_mas_puntos = max(registro_puntos, key=registro_puntos.get)
    puntos_mas_puntos = registro_puntos[jugador_mas_puntos]
    print(f"Jugador con más puntos: {jugador_mas_puntos} con {puntos_mas_puntos} puntos.")

    #el promedio de puntos de todos los jugadores
    if registro_puntos:
        promedio_puntos = sum(registro_puntos.values()) / len(registro_puntos)
        print(f"Promedio de puntos: {promedio_puntos:.2f}")
    else:
        print("No hay jugadores registrados.")