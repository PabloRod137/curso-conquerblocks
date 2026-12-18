ventas = []

def agregar_ventas(product, precio):
    """
    Agrega una venta al registro de ventas.
    
    Args:
        product (str): Nombre del producto vendido.
        precio (float): Precio del producto vendido.
    """
    venta = {
        "producto": product,
        "precio": precio
    }
    ventas.append(venta)

def mostrar_ventas():
   for venta in ventas:
       print(f"Producto: {venta['producto']}, Precio: {venta['precio']}")


agregar_ventas("chaleco", 10.99)
agregar_ventas("camisa", 15.49)
agregar_ventas("camiaseta", 7.99)
mostrar_ventas()



