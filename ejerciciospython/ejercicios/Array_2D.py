# 9. Crea un array lleno de 1s con una longitud dada por el usuario
import numpy as np

array_usuario = int(input("Introduce la longitud del array: "))
array_3 = np.ones(array_usuario)
print("Array inicial:", array_3)

# 10. Cambia la forma del array para que sea de dos dimensiones
# Si la longitud no es divisible por 2, rellenamos con ceros
filas = 2
if array_usuario % filas != 0:
    # Calculamos cuántos elementos faltan para que sea divisible por 2
    elementos_faltantes = filas - (array_usuario % filas)
    array_3 = np.append(array_3, [0] * elementos_faltantes)  # Rellenar con ceros

columnas = len(array_3) // filas  # Calcula las columnas automáticamente
array_3 = array_3.reshape(filas, columnas)
print("Array 3 con forma (2, columnas):\n", array_3)

# 11. Crea una “matriz identidad” con la misma forma que el array anterior (filas, columnas)
# Nota: Una matriz identidad solo puede ser cuadrada, así que usamos el número de filas
array_identidad = np.eye(filas, columnas)
print("Matriz identidad de 2 filas y columnas:\n", array_identidad)

# 12. Concatena ambas estructuras horizontalmente y verticalmente
# Concatenación horizontal
array_concat_horizontal = np.concatenate((array_3, array_identidad), axis=1)
print("Concatenación horizontal:\n", array_concat_horizontal)

# Concatenación vertical
array_concat_vertical = np.concatenate((array_3, array_identidad), axis=0)
print("Concatenación vertical:\n", array_concat_vertical)