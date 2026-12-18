#Supongamos que tienes un conjunto de calificaciones de un grupo de estudiantes en un
#curso. Cada estudiante tiene cuatro calificaciones: dos exámenes, un trabajo final y una
#participación en clase. Quieres calcular la nota final de cada estudiante, donde los
#exámenes valen un 30% cada uno, el trabajo final vale un 30% y la participación en clase
#vale un 10%. Para ello, puedes usar NumPy para crear un array de 4 columnas y n filas,
#donde n es el número de estudiantes. Cada columna representa una de las calificaciones
#y cada fila representa un estudiante. Luego, puedes usar operaciones de NumPy para
#calcular la nota final de cada estudiante y almacenarla en un nuevo array de una sola
#columna.

#importar numpy
import numpy as np  

#definir el número de estudiantes
num_estudiantes = int(input("Introduce el número de estudiantes: "))    
n = num_estudiantes
#crear un array de calificaciones aleatorias
calificaciones = np.random.randint(0, 11, size=(n, 4))  # Calificaciones entre 0 y 100
print("Calificaciones de los estudiantes:\n", calificaciones)
#definir cada porcentaje de cada nota
examen1 = 0.3
examen2 = 0.3
trabajo_final = 0.3
participacion = 0.1
#calcular la nota final de cada estudiante en un nuuevo array
notas_finales = (calificaciones[:, 0] * examen1 + calificaciones[:, 1] * examen2 +
                 calificaciones[:, 2] * trabajo_final + calificaciones[:, 3] * participacion)
print("Notas finales de los estudiantes:\n", notas_finales)
