"""Implementa una función recursiva llamada factorial que calcule el factorial de
un número entero positivo. El factorial de un número n se define como el
producto de todos los números enteros positivos desde 1 hasta n.
(El factorial de 0 y de 1 es igual a 1)

Por ejemplo, el factorial de 5 es 5 * 4 * 3 * 2 * 1 = 120.
La función debe recibir un número entero positivo y devolver su factorial."""

def factorial(n):
    """Calcula el factorial de un número entero positivo de forma recursiva."""
    if n < 0:
        raise ValueError("El número debe ser un entero positivo.")
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
# Ejemplo de uso
if __name__ == "__main__":
    try:
        numero = int(input("Introduce un número entero positivo: "))
        resultado = factorial(numero)
        print(f"El factorial de {numero} es {resultado}.")
    except ValueError as e:
        print(e)
        