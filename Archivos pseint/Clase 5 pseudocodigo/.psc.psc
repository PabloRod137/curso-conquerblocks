Algoritmo caja_rara
	Definir arrayBidimensional Como texto
	Definir fila, columna, numFilasColumnas Como Entero
	fila = 0
	columna = 0
	numFilasColumnas = 0
	
	Escribir "Introduce el numero de filas y columnas"
	leer numFilasColumnas
	Dimension arrayBidimensional[numFilasColumnas, numFilasColumnas]
	Para fila = 0 hasta numFilasColumnas-1 con paso 1 Hacer
		para columna = 0 hasta numFilasColumnas-1 con paso 1 hacer
			arrayBidimensional[fila, columna] = ""
		FinPara
	FinPara
	
	Para fila = 0 hasta numFilasColumnas-1 con paso 1 Hacer
		para columna = 0 hasta numFilasColumnas-1 con paso 1 hacer
			si fila = columna Entonces
				arrayBidimensional[fila, columna] = "*"
			SiNo
				arrayBidimensional[fila, columna] = " "
			FinSi
		FinPara
	FinPara
	
	Para fila = 0 hasta numFilasColumnas-1 con paso 1 Hacer
		para columna = 0 hasta numFilasColumnas-1 con paso 1 hacer
			si fila = columna Entonces
				Escribir arrayBidimensional[fila, columna] " " Sin Saltar
			sino 	
			FinPara
			
			Escribir " "
	FinPara
		

		
				
				
FinAlgoritmo
