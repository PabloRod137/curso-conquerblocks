#Pedir un numero al usuario
Numero = int(input("Introduce un numero entero (maxima anchura): "))    

#Crear un bucle ascendente que imprima los numeros desde 1 hasta el numero introducido por el usuario con asteriscos y salto de linea
for i in range(1, Numero + 1):
    print("*" * i)

#crear un bucvle descendente que imprima los numeros desde el numero introducido por el usuario hasta 1
for i in range(Numero -1, 0, -1):
    print("*" * i)