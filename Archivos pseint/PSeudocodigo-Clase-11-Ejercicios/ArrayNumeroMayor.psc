Funcion numAlto = numeroMasAlto(ArrayNume)
	//definir y arrancar Funcion 
	Definir i, numAlto Como Entero
	i = 0
	numAlto = 0
	para i = 1 hasta 10 - 1 con paso 1  Hacer
		si arrayNume[i] > numAlto Entonces
			numAlto = ArrayNume[i]
		FinSi
	FinPara
FinFuncion

Algoritmo ArrayNumeroMayor
	
	//definir y arrancar variables
	Definir array, i, num Como Entero
	dimension array[10]
	i = 0
	num = 0
	//crear array
	para i = 0 hasta 10 - 1 con paso 1 Hacer
		array[i] = azar(100)
	FinPara
	
	//llamar a la Funcion 
	num = numeroMasAlto(array)
	//imprimir array
	Para i = 0 Hasta 10-1 Con Paso 1 Hacer
		Escribir array[i], " " Sin Saltar
	FinPara
	Escribir "" //Salto de línea
	Escribir "El número más alto es el ", num
FinAlgoritmo
