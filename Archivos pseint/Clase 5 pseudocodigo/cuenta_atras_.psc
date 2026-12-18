Algoritmo cuenta_atras_
	definir num, i Como Entero
	num = 0
	i = 0
	escribir "Introduce un numero entero"
	leer num
	para i = num Hasta 1 con paso -1 Hacer
		si i % 2 <> 0 Entonces
			mostrar i
		FinSi
	FinPara
	
FinAlgoritmo
