# Pedir al usuario el numero de tarjeta
numero_tarjeta = input("Introduce el número de tarjeta: ")

# --- Determinar la longitud del numero de la tarjeta de credito
longitud = len(numero_tarjeta)

print("*" * (longitud-4) + numero_tarjeta[longitud-4:longitud])
