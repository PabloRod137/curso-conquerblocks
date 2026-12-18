Funcion Multiplos_2_3(nume)
	//Escribir la Funcion 

	si (nume mod 2 = 0) y (nume mod 3 = 0) Entonces
		Escribir "El " nume " es multiplo de 2 y de 3"
		si (nume mod 2 = 0) Entonces
			Escribir "El " nume " es multiplo de 2"
			si (nume mod 3 = 0) Entonces
				Escribir "El " nume " es multiplo de 3"
			sino 
				Escribir "El " nume " no es multiplo ni de 2 ni de 3"
			FinSi
		FinSi
	FinSi
FinFuncion


Algoritmo Multiplos
	//Definir e inicializar variables
	DEfinir num Como Entero
	num = 0
	
	//Pedir numeros en pantalla
	Escribir "Introduce un numero"
	leer num
	//llamar a la Funcion 
	Multiplos_2_3(num) 
	
	Escribir ""
	Escribir "Gracias y adios"
FinAlgoritmo
