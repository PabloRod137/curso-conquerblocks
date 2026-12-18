#Pedir al usuario 4 numeros y devuelvelos colocados en orden ascendente

#iniciar una lista

#pedir numeros y crear un bucle
Lista_numeros = []
for i in range(4):
    num = int(input("Introduce el numero: "))
    Lista_numeros.append(num) 

#ordenar la lista
Lista_numeros.sort()  

#imprimir la lista ordenada
print("Los numeros ordenados son: ", Lista_numeros)