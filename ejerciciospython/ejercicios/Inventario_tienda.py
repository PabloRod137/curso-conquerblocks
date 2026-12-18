#Vas a crear un pequeño sistema de inventario. El programa debe mostrar un menú con las siguientes opciones:

#Añadir producto (nombre y cantidad)
import numpy as np
inventario = np.array([1, 2, 3, 4, 5])
#Modificar producto (nombre y cantidad)
#preguntar que productos van en el inventario
productos = input("¿Qué productos van en el inventario? (separados por comas): ")
productos = productos.split(",")


#Modificar cantidad de un producto (nombre y nueva cantidad)
cantidad_productos = input("¿Qué cantidad de productos van en el inventario? (separados por comas): ")
productos = productos.split(",")
#Buscar producto por nombre
print(inventario)
#Salir

#Cada producto debe guardarse como un diccionario con nombre y cantidad, dentro de una lista llamada inventario.
#🧠 Pista: Usa funciones si quieres organizar mejor el código.