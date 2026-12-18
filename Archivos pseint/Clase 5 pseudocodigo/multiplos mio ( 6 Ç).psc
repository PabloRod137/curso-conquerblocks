Algoritmo multiplo_ mio
	definir num, i como entero
	num = 0
	i = 0
	Escribir "Introduce un numero"
	leer num
	Escribir "Estos son los numero multiplos de 2 y 3 hasta " num 
	para i = 1 hasta num con paso 1 hacer
	si (i mod 2 = 0) y (i mod 3 = 0) Entonces
		escribir i
	FinSi
FinPara

	
FinAlgoritmo
