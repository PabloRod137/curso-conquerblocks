#Tienes una tienda y deseas realizar un seguimiento de las ventas diarias
#de tus productos. Cada producto tiene un nombre y una cantidad
#vendida. Implementa un programa en Python que utilice un diccionario
#para almacenar la información de las ventas. El programa debe permitir
#registrar las ventas de productos, actualizar la cantidad vendida de un
#producto existente y calcular el total de ventas diarias.

ventas = {}
ventas["Producto1"] = 14
ventas["Producto2"] = 20
ventas["Producto3"] = 10
# Actualizar la cantidad vendida del producto3
ventas["producto1"] = ventas["Producto1"] + 5


# Calcular el total de ventas diarias
ventas_diarias = sum(ventas.values())

#imprimir el resgistro de ventas
print("Registro de ventas:")
for producto, cantidad in ventas.items():
    print(producto + ":", str(cantidad))

    print("Total de ventas diarias:" + str(ventas_diarias))
