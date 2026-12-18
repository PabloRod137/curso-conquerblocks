#Crea un script que pida al usuario 4 números diferentes y imprima el mayor de los cuatro por 
#pantalla.

# #pedir un numero al usuario
a = float(input("Dame un número: "))
b = float(input("Dame otro número: "))
c = float(input("Dame otro número: "))
d = float(input("Dame otro número: "))   

# #comprobar si el numero1 es mayor que el numero2 y el numero3 y el numero4
if (a>b):
    a, b = b, a
# #comprobar si el numero2 es mayor que el numero1 y el numero3 y el numero4
if (b>c):
    b, c = c, b
# #comprobar si el numero3 es mayor que el numero1 y el numero2 y el numero4
if (c>d):
    c, d = d, c 

    #imprimir los numero de mayor a menor
print("El número mayor es: " ,d)
print("El orden de los numeros de menor a mayor es: " , a, b, c, d)

  
# #fin del programa