Algoritmo sumador_ej_2
	definir num1, num2, numeroInicial, suma Como Entero
	num1 = 0
	num2 = 0
	numeroInicial = 0
	suma= 0

	escribir "Introduce primer numero"
	leer num1
	Escribir "Introduce el segundo numero"
	leer num2
	numeroInicial = num1 + 1
	Mientras numeroInicial < num2 Hacer
		suma = suma + numeroInicial
		numeroInicial = numeroInicial + 1
	FinMientras
	Escribir "la suma de todos los numeros entre ", num1, " y ", num2, " es ", suma
FinAlgoritmo
