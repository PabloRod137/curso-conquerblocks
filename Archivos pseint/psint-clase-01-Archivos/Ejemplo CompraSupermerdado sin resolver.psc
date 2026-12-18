Algoritmo CompraSupermercado
	Definir precioLeche, precioManzana, precioPollo Como Real
	Definir precioTotalLeche, precioTotalManzana, precioTotalPollo Como Real 
	definir precioSupermercadoA, precioSupermercadoB como Real
	Definir supermercadoEconomico Como Texto
	precioLeche = 0
	precioPollo = 0
	precioManzana = 0
	precioTotalLeche = 0
	precioTotalManzana = 0
	precioTotalPollo = 0
	precioSupermercadoA = 0
	precioSupermercadoB = 0
	supermercadoEconomico = ""
	//1. Para el supermercado "A":
	//a. Ver el precio de la botella de leche, del pollo y de la manzana
	Escribir "precioLeche"
	Leer precioLeche
	Escribir "precioPollo"
	Leer precioPollo
	Escribir "precioManzana"
	Leer precioManzana
	//b. Calcular el precio de cada conjunto de productos
	//Lista compra: 3 botellas de leche, 1 pollo y 4 manzanas
	precioTotalLeche = precioLeche * 3 
	precioTotalPollo = precioPollo * 1
	precioTotalManzana = precioManzana * 4
	//c. Calcular el precio total mediante la suma de los precios
	//de cada conjunto de productos
	precioSupermercadoA = precioTotalLeche + precioTotalManzana + precioTotalPollo
	//2. Para el supermercado "B":
	//a. Ver el precio de la botella de leche, del pollo y de la manzana
	Escribir "precioLeche"
	Leer precioLeche
	Escribir "precioPollo"
	Leer precioPollo
	Escribir "precioManzana"
	Leer precioManzana
	//b. Calcular el precio de cada conjunto de productos
	precioTotalLeche = precioLeche * 3 
	precioTotalPollo = precioPollo * 1
	precioTotalManzana = precioManzana * 4
	//c. Calcular el precio total mediante la suma de los precios
	//de cada conjunto de productos
	precioSupermercadoB = precioTotalLeche + precioTotalManzana + precioTotalPollo
	//3. Comparar el precio total de la compra en el supermercado "A"
	//con el precio total en el supermercado "B"
	Si precioSupermercadoA > precioSupermercadoB Entonces
		supermercadoEconomico = "supermercadoB"
	SiNo
		supermercadoEconomico = "supermercadoA"
	FinSi
	Escribir supermercadoEconomico
	//4. Obtener el supermercado donde la compra es más económica

FinAlgoritmo
