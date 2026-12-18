# Pedir al usuario 4 números diferentes
a = float(input("Dame un número: "))
b = float(input("Dame otro número: "))
c = float(input("Dame otro número: "))
d = float(input("Dame otro número: "))

# Crear una lista con los números
numeros = [a, b, c, d]

# Ordenar la lista de menor a mayor
numeros.sort()

# Imprimir el número mayor (último en la lista)
print("El número mayor es:", numeros[-1])

# Imprimir los números en orden de menor a mayor
print("El orden de los números de menor a mayor es:", numeros)