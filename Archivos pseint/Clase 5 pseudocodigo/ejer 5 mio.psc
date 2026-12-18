Algoritmo sin_titulo
	definir num como entero
	num = 0
	
	Repetir
		Escribir "Introduce un numero"
		leer num
		si num > 10 Entonces
			escribir "El numero es mayor que 10"
		sino 
			si num < 10 Entonces
				Escribir "El numero es menor que 10"
			sino 
				Escribir "El numero es igual a 10"
			FinSi
		FinSi
	
	Hasta Que num = 0 
	Escribir "El numero es igual a 0, adios!"
	
FinAlgoritmo
