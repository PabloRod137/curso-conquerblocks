Algoritmo pista_tenis
	Definir minutos Como Entero
	definir precio, precioTotal Como Real
	minutos = 0
	precio =  0.2
	precioTotal = minutos * precio
	
	Escribir "Introduce el numero de minutos que has jugado"
	leer minutos
	si minutos <= 90 Entonces
		precioTotal = minutos * precio
			escribir "El precio es de: " precioTotal " "
		sino
		precioTotal = minutos * precio - 0.1 
		escribir "El precio que tiene que pagar es de : " precioTotal " "
	FinSi
FinAlgoritmo
