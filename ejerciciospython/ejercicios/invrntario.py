# empresa de logistica y haremos un programa que gestione un inventario de productos.

def buscar_cantidad_producto(inventario, codigo_producto, inicio = 0, fin = None):
    """
    Busca la cantidad de un producto en el inventario.
    :param inventario: Diccionario con productos y sus cantidades.
    :param producto: Nombre del producto a buscar.
    :return: Cantidad del producto o mensaje si no se encuentra.
    """
    if fin is None:
        fin = len(inventario) - 1

    if inicio > fin:
        return "Producto no encontrado"

    medio = (inicio + fin) // 2
    producto_actual = list(inventario.keys())[medio]

    if producto_actual == codigo_producto:
        return inventario[producto_actual]
    elif producto_actual < codigo_producto:
        return buscar_cantidad_producto(inventario, codigo_producto, medio + 1, fin)
    else:
        return buscar_cantidad_producto(inventario, codigo_producto, inicio, medio - 1)
def main():
    inventario = {
        "A001": 50,
        "A002": 30,
        "A003": 20,
        "B001": 15,
        "B002": 10,
        "C001": 5,  
        "C002": 0,
        "D001": 100,
        "D002": 75,
        "E001": 60,
    }

    codigo_producto = input("Ingrese el código del producto a buscar: ").strip().upper()
    cantidad = buscar_cantidad_producto(inventario, codigo_producto)

    if isinstance(cantidad, int):
        print(f"La cantidad del producto {codigo_producto} es: {cantidad}")
    else:
        print(cantidad)
if __name__ == "__main__":
    main()
# Este programa gestiona un inventario de productos y permite buscar la cantidad de un producto específico.
# Utiliza una búsqueda binaria para encontrar el producto de manera eficiente.
