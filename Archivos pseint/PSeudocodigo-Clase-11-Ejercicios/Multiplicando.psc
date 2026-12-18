Funcion TablaDeMultiplicar(nume)
	//hacer funcion mediante bucle
	
	definir i, resultado Como Entero
	i = 0
	resultado = 0
	Escribir "Tabla de multiplicar del " nume
	Escribir "-------------------------"
	
	Para i = 1 hasta 10 con paso 1 Hacer
		resultado = nume * i
		Escribir nume " x " i " = " resultado
	FinPara
	
FinFuncion

Algoritmo Multiplicando
	//definir variables e iniciarlas
	definir num Como Entero
	num = 0
	
	//pedir numero por pantalla
	Escribir "Por favor, introduce un numero para hacer la tabla de multiplicar"
	leer num
	
	//llamar a la Funcion 
	TablaDeMultiplicar(num) 
	
	
FinAlgoritmo
