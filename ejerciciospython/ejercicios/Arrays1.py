#1. Crea un array_1 lleno ceros con una longitud de 8 elementos.
import numpy as np
array_1 = np.zeros(8)
print(array_1)
#2. Haz que todos los elementos de este array sean igual a 2
array_1.fill(2)
print(array_1)
#3. Crea un array_2 que contenga todos los números pares del 1 al 10.
array_2 = np.arange(0, 11, 2)
print(array_2)

#4. Suma todos los elementos del array_2 usando un bucle y 

suma_array_1 = np.sum(array_1)
print(array_1)
#después usando un método de numpy. Compara los resultados

#5. Revierte array_2 y guárdalo en una variable independiente.
array_2_revertido = array_2[::-1]  # Revertir correctamente array_2
print("Array 2 revertido:", array_2_revertido)

#6. Encuentra los elementos comunes entre array_1 y array_2 y entre array_2 y
#array_2_revertido
#(Pista: Investiga el uso de intersect1d() de numpy)
# Encuentra los elementos comunes entre array_1 y array_2
common_1_2 = np.intersect1d(array_1, array_2)
print("Elementos comunes entre array_1 y array_2:", common_1_2)

# Encuentra los elementos comunes entre array_2 y array_2_revertido
common_2_reverted = np.intersect1d(array_2, array_2_revertido)
print("Elementos comunes entre array_2 y array_2_revertido:", common_2_reverted)
#7. Crea un arrays lleno de 1s con una longitud dada por el usuario
array_usuario = int(input("Introduce la longitud del array: "))
array_3 = np.ones(array_usuario)
print(array_3)
