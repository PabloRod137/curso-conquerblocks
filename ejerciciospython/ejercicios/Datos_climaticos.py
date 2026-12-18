#Supongamos que tienes un conjunto de datos de clima que contiene información sobre la
#temperatura, la humedad y la presión atmosférica en una ciudad durante un año. Quieres
#analizar estos datos para determinar cuál fue la temperatura promedio de cada mes, cuál
#fue la humedad promedio y la presión atmosférica promedio durante todo el año. Para
#ello, puedes usar NumPy para cargar los datos en un array de 3 columnas y n filas, donde
#n es el número de mediciones. Luego, puedes usar operaciones de NumPy para filtrar los
#datos por mes y calcular las medias de temperatura, humedad y presión atmosférica
#correspondientes.
import numpy as np
#Crear un array con datos: temperatura, humedad y presión y mes de la medición con los doce meses
datos_climaticos = np.array([
    [15.0, 60.0, 1013.0, 1],
    [17.5, 62.0, 1011.0, 1],
    [18.0, 64.0, 1012.0, 1],
    [16.0, 63.0, 1013.5, 2],
    [15.5, 61.0, 1014.5, 2],
    [19.0, 66.0, 1011.5, 2],
    [16.5, 65.0, 1012.5, 2],
    [14.5, 59.0, 1013.5, 3],
    [13.0, 58.0, 1014.0, 3],
    [12.5, 57.0, 1015.0, 3],
    [11.0, 56.0, 1014.5, 4],
    [10.5, 55.0, 1015.5, 4],
    [9.0, 54.0, 1016.0, 4],
    [8.5, 53.0, 1017.0, 5],
    [7.0, 52.0, 1016.5, 5],
    [6.5, 51.0, 1017.5, 5],
    [5.0, 50.0, 1018.0, 6],
    [4.5, 49.0, 1017.0, 6],
    [3.0, 48.0, 1018.5, 6],
    [2.5, 47.0, 1019.0, 7],
    [1.0, 46.0, 1020.0, 7],
    [2.0, 45.0, 1019.5, 7],
    [27.5, 85.0, 1008.5, 8],
    [28.0, 86.0, 1007.5, 8],
    [26.0, 84.0, 1009.0, 8],
    [25.5, 83.0, 1010.0, 9],
    [24.5, 82.0, 1011.5, 9],
    [23.0, 81.0, 1012.5, 9],
    [22.5, 80.0, 1013.0, 10],
    [21.0, 79.0, 1014.0, 10],
    [20.5, 78.0, 1014.5, 10],
    [19.0, 77.0, 1015.5, 11],
    [18.5, 76.0, 1016.5, 11],
    [32.5, 95.0, 1006.5, 11],   
    [31.0, 94.0, 1007.5, 12],
    [30.5, 93.0, 1008.0, 12],
    [29.5, 92.0, 1009.5, 12],
    [28.0, 91.0, 1010.5, 12],
])
#calcular la temeperatura media por mes
temperatura_media = np.zeros(12)    
for mes in range(1, 13):
    temperaturas_mes = datos_climaticos[datos_climaticos[:, 3] == mes][:, 0]
    temperatura_media[mes - 1] = np.mean(temperaturas_mes)
    
#calcular la humedad media por mes
humedad_media = np.zeros(12)
for mes in range(1, 13):
    humedad_mes = datos_climaticos[datos_climaticos[:, 3] == mes][:, 1]
    humedad_media[mes - 1] = np.mean(humedad_mes)
    
#calcular la presión media por mes
presion_media = np.zeros(12)
for mes in range(1, 13):
    presion_mes = datos_climaticos[datos_climaticos[:, 3] == mes][:, 2]
    presion_media[mes - 1] = np.mean(presion_mes)
    

    print(f"Temperatura media en el mes {mes}: {temperatura_media[mes - 1]} °C")
    print(f"Humedad media en el mes {mes}: {humedad_media[mes - 1]} %")
    print(f"Presión media en el mes {mes}: {presion_media[mes - 1]} hPa")