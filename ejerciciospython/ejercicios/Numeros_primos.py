#imprimir todos los numeros primos del 2 al 100
#inicializar una lista de numeros primos
numeros_primos = []
#recorrer los numeros del 2 al 100
for i in range(2, 101): #recorrer los numeros del 2 al 100
    primo = True #inicializar la variable primo como True
    for j in range(2, i): #recorrer los numeros del 2 al numero actual
        if i % j == 0: #si el numero es divisible por otro numero
            primo = False #el numero no es primo
            break #salir del bucle
    if primo: #si el numero es primo
        numeros_primos.append(i) #añadir el numero a la lista de numeros primos
#imprimir la lista de numeros primos
print("Los numeros primos del 2 al 100 son: ", numeros_primos) #imprimir la lista de numeros primos