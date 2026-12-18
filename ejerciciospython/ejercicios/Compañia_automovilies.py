# Cantidad de coches vendidos por modelo
Precio_RBM_serie1 = 20000  
Precio_RBM_serie_plus = 35000  
Precio_RBM_todoterreno = 60000  
# Preguntar cuantos coches se han vendido de cada modelo
RBM_serie1 = int(input("¿Cuántos coches de la serie 1 se han vendido? "))
RBM_serie_plus = int(input("¿Cuántos coches de la serie plus se han vendido? "))
RBM_todoterreno = int(input("¿Cuántos coches de la serie todoterreno se han vendido? "))

# Tasas de comisión por modelo
tasa_comision_serie1 = 0.03
tasa_comision_serie_plus = 0.05
tasa_comision_todoterreno = 0.07

# Calcular la comisión total por cada modelo
comision_total_serie1 = RBM_serie1 * Precio_RBM_serie1 * tasa_comision_serie1
comision_total_serie_plus = RBM_serie_plus * Precio_RBM_serie_plus * tasa_comision_serie_plus
comision_total_todoterreno = RBM_todoterreno * Precio_RBM_todoterreno * tasa_comision_todoterreno

# Imprimir los resultados
print("La comisión del vendedor por cada coche vendido de la serie 1 es de", comision_total_serie1, "euros")
print("La comisión del vendedor por cada coche vendido de la serie plus es de", comision_total_serie_plus, "euros")
print("La comisión del vendedor por cada coche vendido de la serie todoterreno es de", comision_total_todoterreno, "euros")
# Calcular la comisión total
comision_total = comision_total_serie1 + comision_total_serie_plus + comision_total_todoterreno 
print("La comisión total del vendedor es de", comision_total, "euros")
#fin
