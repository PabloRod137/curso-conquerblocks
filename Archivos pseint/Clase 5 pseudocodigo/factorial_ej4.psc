Algoritmo factorial_ej4
	//Pedir un número (entero) y calcular su factorial (entero) 
	definir num, i, factorial Como Entero
	num = 0
	i = 0
	factorial = 1
	escribir " Introduce un numero entre 0 y 9"
	leer num
	para i = 1 hasta num con paso 1 Hacer
		factorial = factorial * i
	FinPara
	escribir " el factorial de " num, " es ", factorial
	//Recordatorio: el factorial de un número se calcula mul plicando los números desde el 
	//1 hasta el propio número, incluidos los números intermedios 
FinAlgoritmo
