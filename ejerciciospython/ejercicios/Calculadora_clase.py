# ghacer una calculadora basica que suma, reste, divida y multiplique dos numeros

class calculadora:
    def __init__(self):
        pass

    def sumar(self, a, b):
        return a + b

    def restar(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            return "Error: División por cero"
        return a / b
    
calculadora = calculadora()
print(calculadora.sumar(5, 3))  # Ejemplo de uso de la calculadora
print(calculadora.restar(5, 3))  # Ejemplo de uso de la calculadora
print(calculadora.multiplicar(5, 3))  # Ejemplo de uso de la calculadora
print(calculadora.dividir(5, 3))  # Ejemplo de uso de la calculadora
print(calculadora.dividir(5, 0))  # Ejemplo de división
