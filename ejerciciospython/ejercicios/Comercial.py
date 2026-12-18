#Eres un comercial trabajando para una compañía que vende diversos productos. Quieres crear un
#programa para realizar un seguimiento de los productos que has vendido y el valor total de las
#ventas. Supongamos que hay un total de 10 productos.
#Tú has vendido 5 de estos productos en las siguientes cantidades:
#Producto 1: 3 unidades
#Producto 2: 1 unidad
#Producto 5: 7 unidades
#Producto 6: 2 unidades
#Producto 9 : 4 unidades
#Los precios de cada uno de estos productos son como siguen:
#Producto 1: 30.0 EU	 	 Producto 6: 44.0 EU
#Producto 2: 9.8 EU	 	 Producto 7: 21.2 EU
#Producto 3: 42.5 EU	 	 Producto 8: 53.2 EU
#Producto 4: 32.6 EU	 	 Producto 9: 25.3 EU
#Producto 5: 71.5 EU	 	 Producto 10: 57.8 EU
#Crea un script que dada una lista con los productos, sus precios y las unidades vendidas, imprima
#la cantidad total de ventas, el dinero facturado por producto y el dinero total.

lista_productos = ["Producto 1", "Producto 2", "Producto 3", "Producto 4", "Producto 5", "Producto 6", "Producto 7", "Producto 8", "Producto 9", "Producto 10"]
lista_precios = [30.0, 9.8, 42.5, 32.6, 71.5, 44.0, 21.2, 53.2, 25.3, 57.8]

lista_unidades_vendidas = [3, 1, 0, 0, 7, 2, 0, 0, 4, 0]
lista_ventas = [] #lista para almacenar las ventas
total_ventas = 0 #variable para almacenar el total de ventas    

#Recorrer la lista de productos y precios
for i in range(len(lista_productos)): #recorrer la lista de productos
    #calcular el dinero facturado por producto
    dinero_facturado = lista_precios[i] * lista_unidades_vendidas[i] #calcular el dinero facturado por producto
    lista_ventas.append(dinero_facturado) #agregar el dinero facturado a la lista de ventas
    total_ventas += dinero_facturado #sumar el dinero facturado al total de ventas
    #imprimir el dinero facturado por producto
    print("El dinero facturado por ", lista_productos[i], " es: ", dinero_facturado, " EU") #imprimir el dinero facturado por producto
#imprimir el total de ventas
print("El total de ventas es: ", total_ventas, " EU") #imprimir el total de ventas
#imprimir la lista de ventas
print("La lista de ventas es: ", lista_ventas) #imprimir la lista de ventas
#imprimir la lista de productos y precios
for i in range(len(lista_productos)): #recorrer la lista de productos
    print("El producto ", lista_productos[i], " tiene un precio de: ", lista_precios[i], " EU") #imprimir el producto y su precio