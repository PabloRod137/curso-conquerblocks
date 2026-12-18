#El abecedario latino es un sistema de escritura alfabético más usado del mundo hoy en día. Se
#compone de 26 letras principales, más ciertas modificaciones y letras adicionales según el idioma
#del que se trate (por ejemplo, en castellano y gallego se incluye la ”ñ”, en portugués, francés y
#catalán la ”Ç”, en alemán la ”ß”, etc.).
#Aplicar el cifrado ROT13 a un texto se reduce a examinar sus caracteres alfabéticos y sustituirlos
#por la letra que está 13 posiciones por delante en el alfabeto, volviendo al principio si es necesario
#y conservando las mayúsculas y minúsculas: a se convierte en n, B se convierte en O, y así hasta
#la Z, que se convierte en M. Solo quedan afectadas las 26 letras principales que aparecen en el
#alfabeto latino; los números, símbolos, espacios y otros caracteres se dejan igual. 

#Escribe un programa que aplique el cifrado ROT13 a un texto introducido por el usuario. El
#programa debe pedir al usuario que introduzca un texto y luego aplicar el cifrado ROT13 a ese texto.

texto = input("Introduce un texto: ") #texto a cifrar
texto_cifrado = "" #texto cifrado

#repasar texto y cifrarlo
for i in range(len(texto)): #recorrer el texto
    if texto[i].isalpha(): #si el caracter es una letra
        if texto[i].isupper(): #si la letra es mayuscula
            texto_cifrado += chr((ord(texto[i]) - 65 + 13) % 26 + 65) #cifrar la letra mayuscula
        else: #si la letra es minuscula
            texto_cifrado += chr((ord(texto[i]) - 97 + 13) % 26 + 97) #cifrar la letra minuscula
    else: #si no es una letra
        texto_cifrado += texto[i] #agregar el caracter sin cifrar
#imprimir el texto cifrado  
print("El texto cifrado es: ", texto_cifrado) #imprimir el texto cifrado