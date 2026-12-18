#Supongamos que tienes un conjunto de datos de ventas de una tienda durante un año.
#Cada fila representa una venta y tiene tres columnas: la fecha de la venta, el monto de la
#venta y la categoría de producto vendido (por ejemplo, electrónicos, ropa, alimentos,
#etc.). Quieres analizar estos datos para determinar cuánto fue el monto total de ventas en
#cada mes. Para ello, puedes usar NumPy para cargar los datos en un array de 3
#columnas y n filas, donde n es el número de ventas. Luego, puedes usar operaciones de
#NumPy para filtrar los datos por mes y sumar los montos de venta correspondientes.

import numpy as np
ventas = np.array([
    ['2023-01-15', 150.0, 'Electrónicos'],
    ['2023-01-18', 100.0, 'Ropa'],
    ['2023-01-20', 200.0, 'Electrónicos'],
    ['2023-01-22', 50.0, 'Alimentos'],
    ['2023-01-25', 300.0, 'Electrónicos'],
    ['2023-02-01', 150.0, 'Ropa'],
    ['2023-02-05', 100.0, 'Electrónicos'],
    ['2023-02-10', 200.0, 'Alimentos'],
    ['2023-02-15', 50.0, 'Ropa'],
    ['2023-03-01', 250.0, 'Electrónicos'],
    ['2023-03-05', 100.0, 'Alimentos'],
    ['2023-03-10', 150.0, 'Ropa'],
    ['2023-01-20', 200.0, 'Ropa'],
    ['2023-01-25', 50.0, 'Alimentos'],
    ['2023-02-05', 100.0, 'Electrónicos'],
    ['2023-02-10', 300.0, 'Electrónicos'],
    ['2023-02-15', 100.0, 'Alimentos'],
    ['2023-03-05', 250.0, 'Electrónicos'],
    ['2023-03-10', 50.0, 'Ropa'],
])
print(ventas)
#extraer fechas
fechas =np.array([venta[0] for venta in ventas])
print(fechas)
#extraer el mes
meses = np.array([int(fecha.split('-')[1]) for fecha in fechas])
print(meses)
#sumar los montos de venta por mes

for mes in range(1, 13):
    ventas_mes = ventas[meses == mes]
    print(f"Ventas en el mes {mes}:")
    print(ventas_mes)

#sumar ventas por mes
ventas_por_mes = np.zeros(12)
for mes in range(1, 13):
    ventas_mes = ventas[meses == mes]
    total_ventas_mes = np.sum([float(venta[1]) for venta in ventas_mes])
    ventas_por_mes[mes - 1] = total_ventas_mes
    print(f"Ventas totales en el mes {mes}: {total_ventas_mes}")