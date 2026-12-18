def saludar(nombre):
    """Función que saluda al usuario con su nombre."""
    print("Hola, " + nombre + ". ¡bienvenido!")

saludar("Juan")

"""Crea una función llamada "suma" que tome dos parámetros "a" y "b" e
imprima la suma de ambos."""
def suma(a, b):
    """Función que suma dos números y muestra el resultado."""
    resultado = a + b
    print(f"La suma de {a} y {b} es: {resultado}")
suma(5, 10)

""". Escribe una función llamada "calcular_area_rectangulo" que tome dos
parámetros "base" y "altura" y calcule el área de un rectángulo."""
def calcular_area_rectangulo(base,altura):
    area = base* altura
    print(f"El área del rectángulo con base {base} y altura {altura} es: {area}")
calcular_area_rectangulo(5, 10)

"""Define una función llamada "imprimir_lista" que tome una lista como
parámetro y la imprima en la consola."""
def imprimir_lista(lista):
    for elemento in lista:
        print(elemento)
imprimir_lista([1, 2, 3, 4, 5])

"""Crea una función llamada "es_par" que tome un número como
parámetro e imprima True si es par, o False si es impar."""
def es_par(numero):
    if numero % 2 == 0:
        print("True")
    else:
        print("False")
es_par(4)
