#Crea un script que dado un número y una potencia compruebe si ese numero elevado a esa
#potencia es par o impar. (Pista: los números pares tiene resto = 0 al dividirlos por 2)

#pedir un numero al usuario
numero = input("Dame un número: ")  

#pedir una potencia al usuario
potencia = input("Dame una potencia: ")

#compobar si el numero elevado a la potencia es par o impar
if int(numero) ** int(potencia) % 2 == 0:
    print("El número elevado a la potencia es par") 
else:
    print("El número elevado a la potencia es impar")   
#fin del programa




