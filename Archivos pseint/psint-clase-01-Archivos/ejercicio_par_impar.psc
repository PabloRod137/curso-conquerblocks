Algoritmo ejercicio_par_impar
	definir num, resto Como Entero
	num = 0
	resto = 0
	Escribir "Introduce un numero entero"
	leer num
	resto = num mod 2
	si resto = 0 Entonces
		Escribir "El numero que has elegido es par"
	sino 
		escribir "El numero es impar"
		
	FinSi
	
FinAlgoritmo
