Algoritmo ejercicio_5_mio
	definir num1, num2 Como Entero
	definir operacion como texto
	definir resultado Como Real
	num1 = 0
	num2 = 0
	operacion = " "
	resultado = 0
	escribir "Introducir primer numero"
	leer num1
	escribir "Introducir segundo numero"
	leer num2
	escribir "Elegir una operacion: sumar, restar, multiplicar o dividir"
	leer operacion
	
	segun operacion hacer
		"sumar":
			resultado = num1 + num2
			escribir "El resultado es " resultado
		"restar":
			resultado = num1 - num2
			escribir "El resultado es " resultado
		"multplicar":
			resultado = num1 * num2
			escribir "El resultado es " resultado
		"dividir":
			si (num2 = 0) entonces
				escribir "Imposible dividir por 0, por favor introduzca otras cifras"
				
			SiNo
			resultado = num1 / num2
			escribir "El resultado es " resultado
		FinSi
		
	FinSegun
	

FinAlgoritmo
