#creamops una lista con las ventas del dia
ventas = [120, 80, 140, 200, 75, 100, 180, 220, 160, 110, 90, 120, 170, 190, 250, 300, 95, 110,
140, 180, 200, 160, 120, 80, 170, 150, 210, 190, 230, 250]

#creamos una lista con los dias de la semana
dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]    

#lista opara guardar que dias se vende mas
ventas_totales = [0, 0, 0, 0, 0, 0, 0]

#recorrer la lista de ventas
dia_venta = 0 #inicializamos el dia de la venta

for venta in ventas: #recorrer la lista de ventas
    ventas_totales[dia_venta] = ventas_totales[dia_venta] + venta
    dia_venta = dia_venta + 1 #sumar 1 al dia de la venta
#si el dia de la venta es 7, volver a 0 
if dia_venta == 7: #si el dia de la venta es 7
    dia_venta = 0 #volver a 0  

#imprimir las ventas realizadas para cada dia de la semana
for i in range(len(dias_semana)): #recorrer la lista de dias de la semana
    print(dias_semana[i]+ ":", ventas_totales[i]) #imprimir el dia y las ventas totales

