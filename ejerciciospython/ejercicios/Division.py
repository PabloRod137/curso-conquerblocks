#Escribir un programa que pida al usuario dos números y muestre por pantalla su división. Si el
#divisor es cero el programa debe mostrar un error.

#pedir un numero al usuario
numero1 = input("Dame un número: ")

#pedir un divisor al usuario
divisor = input("Dame un divisor: ")
#comprobar que el divisor no es cero    
if int(divisor) != 0:
    #realizar la division
    resultado = int(numero1) / int(divisor)
    print("El resultado de la división es: " + str(resultado))
else:
    print("Error: El divisor no puede ser cero")
#fin del programa