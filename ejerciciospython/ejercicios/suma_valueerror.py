# envolver en un bucle while infinito - break

# pedir dos numeros al usuario

#controlar el error: string en vez de int

#sumar los dos numeros
while True:
    try:
        num1 = input("Introduce el primer número: ")
        num2 = input("Introduce el segundo número: ")
        result = int(num1) + int(num2)
    except ValueError:
        print("Error: Debes introducir números enteros.")
    else:
        print(f"La suma de {num1} y {num2} es: {result}")
        break
