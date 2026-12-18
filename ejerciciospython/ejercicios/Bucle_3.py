#pedir una palabra al usuario
palabra = input("Introduce una palabra: ") #palabra a invertir
#imprimir la palabra al reves letra a   letra
for i in range(len(palabra)-1, -1, -1): #recorrer la palabra al reves
    print(palabra[i], end="") #imprimir la letra sin salto de linea