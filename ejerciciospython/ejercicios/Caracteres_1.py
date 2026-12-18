#hacer una lista de frutas con:  manzana, plátano, cereza, pera, higo, frambuesa y fresa.

Lista_de_frutas = ["manzana", "plátano", "cereza", "pera", "higo", "frambuesa", "fresa"]
#imprimir la lista de frutas    
#usar len para contar el numero de frutas
print("El numero de frutas es: ", len(Lista_de_frutas)) #imprimir el numero de frutas
#acceder e imprimir el numero 3
print("La fruta en la posicion 3 es: ", Lista_de_frutas[3]) #imprimir la fruta en la posicion 3
#modifica el segundo y cambialo por mora
Lista_de_frutas[1] = "mora" #modificar la fruta en la posicion 1
#añadir string "mango" al final de la lista
Lista_de_frutas.append("mango") #añadir la fruta al final de la lista
#usar insert, para añadir uva al inicio de la lista 
Lista_de_frutas.insert(0, "uva") #añadir la fruta al inicio de la lista
#usar un bucle para recorrer la lista e imprimir cada fruta por pantalla
for i in range(len(Lista_de_frutas)): #recorrer la lista de frutas
    print("La fruta en la posicion ", i, " es: ", Lista_de_frutas[i]) #imprimir la fruta en la posicion i
#Usa el método pop() para eliminar el último elemento de la lista y guárdalo en una variable
#llamada “ultima_fruta“
ultima_fruta = Lista_de_frutas.pop() #eliminar la ultima fruta de la lista y guardarla en una variable
#Realiza un bucle que recorra la lista e imprima cada una de las frutas por consola
for fruta in Lista_de_frutas: #recorrer la lista de frutas
    print("La fruta es: ", fruta) #imprimir la fruta
#Modifica el script para que imprima también la longitud de cada nombre de fruta por consola
for fruta in Lista_de_frutas: #recorrer la lista de frutas
    print("La fruta es: ", fruta, " y su longitud es: ", len(fruta)) #imprimir la fruta y su longitud
#Modifica el script para que recorra la lista de frutas y solo imprima aquellos nombres que tengan más de 5 caracteres
for fruta in Lista_de_frutas: #recorrer la lista de frutas
    if len(fruta) > 5: #si la longitud de la fruta es mayor que 5
        print("La fruta es: ", fruta, " y su longitud es: ", len(fruta)) #imprimir la fruta y su longitud
# Usa el método remove() para borrar el string “cereza“ de la lista.
Lista_de_frutas.remove("cereza") #eliminar la fruta de la lista
# Usa el método clear() para vaciar la lista.
posicion_pera = Lista_de_frutas.index("pera") #encontrar la posicion de la fruta en la lista
Lista_de_frutas.clear() #vaciar la lista




print("La lista de frutas es: ", Lista_de_frutas) #imprimir la lista de frutas

