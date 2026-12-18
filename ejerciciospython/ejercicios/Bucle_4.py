#pedir al usuario una frase y una letra
frase = input("Introduce una frase: ") #frase a analizar
letra = input("Introduce una letra: ") #letra a contar  

#contar cuantas veces aparece la letra en la frase

contador = 0 #iniciar contador
for i in range(len(frase)): #recorrer la frase
    if frase[i] == letra: #si la letra es igual a la letra introducida por el usuario
        contador += 1 #sumar 1 al contador 
if contador > 0: #si el contador es mayor que 0
    print("La letra ", letra, " aparece ", contador, " veces en la frase: ", frase) #imprimir el resultado        
#si la letra no aparece en la frase
if contador == 0: #si el contador es 0
    print("La letra ", letra, " no aparece en la frase: ", frase) #imprimir que no aparece