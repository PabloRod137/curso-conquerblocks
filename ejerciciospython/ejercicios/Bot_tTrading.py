#pedir al usuario un precio
precio = float(input("Introduce el precio de la acción: "))

#comprobar si hay que comprar o vender
if precio < 100:
    print("Comprar acción")
elif precio >= 100 and precio <= 150:
    print("Mantener acción")
else:
    print("Vender acción")
#fin del programa
