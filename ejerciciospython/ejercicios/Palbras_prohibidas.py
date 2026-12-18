
#Define una lista de 5 palabras aleatorias y una lista de letras prohibidas que contenga tres letras.
#Filtra las palabras en tu lista original crea una nueva lista de palabras filtradas que solo contenga
#aquellas palabras que no tienen ninguna letra prohibida. 

#Crear una lista de cinco palabras aleatorias
palabras = ["perro", "casa", "oceano", "avion", "estratosfera"] 

#Crear una lista de letras prohibidas   
letras_pohibidas = ["i", "r", "u"]
#Crear una lista vacia para almacenar las palabras filtradas

palabras_filtradas = []
 #Recorrer la lista de palabras
for palabra in palabras:
        #Recorrer la lista de letras prohibidas
        for letra in letras_pohibidas:
            #Si la letra prohibida esta en la palabra, salir del bucle
            if letra in palabra:
                break
        #Si no se encontro ninguna letra prohibida, agregar la palabra a la lista filtrada
        else:
            palabras_filtradas.append(palabra)

#Imprimir la lista de palabras filtradas
print("Palabras filtradas: ", palabras_filtradas) #imprimir la lista de palabras filtradas


