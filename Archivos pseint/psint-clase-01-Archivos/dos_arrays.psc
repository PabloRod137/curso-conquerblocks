Algoritmo dos_arrays
	
	Definir arrayOriginal, arrayFinal, fila, columna Como Entero
	dimension arrayFinal[4,4]
	Dimension arrayOriginal[4,4]
	
	
	Para fila = 0 hasta (4 - 1) con paso 1 Hacer
		para columna = 0 hasta (4-1) hacer
			arrayOriginal[fila,columna] = azar(10)
			arrayFinal[fila,columna] = 0
		FinPara
	FinPara
	
	Para fila = 0 hasta (4 - 1) con paso 1 Hacer
		para columna = 0 hasta (4-1) hacer
			arrayFinal[fila,columna] = arrayOriginal[columna,fila]
		FinPara
	FinPara
	Para fila = 0 hasta (4 - 1) con paso 1 Hacer
		para columna = 0 hasta (4-1) hacer
			Escribir arrayOriginal[fila,columna] Sin Saltar
		FinPara
		Escribir ""
	FinPara
	Escribir ""
	
	Para fila = 0 hasta (4 - 1) con paso 1 Hacer
		para columna = 0 hasta (4-1) hacer
			Escribir arrayFinal[fila,columna] Sin Saltar
		FinPara
		Escribir ""
	FinPara

	
FinAlgoritmo
