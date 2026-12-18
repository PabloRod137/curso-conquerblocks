
#1. Crea un array con 15 números enteros aleatorios entre 1 y 100
import numpy as np
array_1 = np.random.randint(1, 101, 15)
print(array_1)
#2. Multiplica todos los elementos del array usando un bucle y después usando un
#método de numpy. Compara los resultados

# Multiplicación usando un bucle
resultado_bucle = 1
for num in array_1:
    resultado_bucle *= num
print("Resultado usando bucle:", resultado_bucle)
# Multiplicación usando numpy
resultado_numpy = np.prod(array_1)
print("Resultado usando numpy:", resultado_numpy)

#3. Crea otro array con 15 números decimales aleatorios entre 0 y 1
import numpy as np

array_decimales = np.random.rand(15)
print(array_decimales)

#4. Suma los elementos de ambos arrays elementos por elemento. Resuélvelo usando un
#operador y después con una función de numpy
#(Pista: busca en google que función de numpy hace esto)
array_suma = array_1 + array_decimales
print("Suma usando operador:", array_suma)
# Suma usando numpy
array_suma_numpy = np.add(array_1, array_decimales)
print("Suma usando numpy:", array_suma_numpy)
#5. Ahora réstalos. Resuélvelo usando un operador y después con una función de numpy
#(Pista: busca en google que función de numpy hace esto)
array_resta = array_1 - array_decimales
print("Resta usando operador:", array_resta)    
# Resta usando numpy
array_resta_numpy = np.subtract(array_1, array_decimales)
print("Resta usando numpy:", array_resta_numpy)

#6. Haz lo mismo con la multiplicación elemento por elemento. Usa un operador y
#después con una función de numpy
#(Pista: busca en google que función de numpy hace esto)
array_multiuplicacion = array_1 * array_decimales
print("Multiplicación usando operador:", array_multiuplicacion) 
# Multiplicación usando numpy
array_multiplicacion_numpy = np.multiply(array_1, array_decimales)
print("Multiplicación usando numpy:", array_multiplicacion_numpy)   

#7. Encuentra el valor más alto del primer array que has creado.
array_1_max = np.max(array_1)
print("Valor máximo del primer array:", array_1_max)
#8. Calcula la media (mean), la mediana (median) y al deviación estandar (standard
#deviation) de los arrays (Nota: No nos importa el significado matemático de estos
#valores, lo importante es que encuentres que función de numpy necesitas. Puedes
#hacer la búsqueda en castellano o en inglés, aunque en inglés muchas veces suele
#haber más resultados).
array_1_mean = np.mean(array_1)
print("Media del primer array:", array_1_mean)
array_1_median = np.median(array_1)
print("Mediana del primer array:", array_1_median)
array_1_std = np.std(array_1)
print("Desviación estándar del primer array:", array_1_std)
array_decimales_mean = np.mean(array_decimales)
print("Media del segundo array:", array_decimales_mean)
array_decimales_median = np.median(array_decimales)
print("Mediana del segundo array:", array_decimales_median)
array_decimales_std = np.std(array_decimales)   
print("Desviación estándar del segundo array:", array_decimales_std)

