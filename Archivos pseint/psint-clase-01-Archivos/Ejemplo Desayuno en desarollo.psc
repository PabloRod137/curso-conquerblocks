Algoritmo Desayuno
	Definir precioCafe Como Real
	Definir precioTostada Como Real
	Definir precioZumodenaranja Como Real
	Definir precioTotalDesayuno Como Real
	Definir devolucion Como Real
	
    precioCafe = 0
	precioTostada = 0
	precioZumodenaranja = 0
	
	//1. Preguntar por el precio del café, de la tostada y del zumo de naranja
	Escribir "Precio cafe"
	Leer precioCafe
	Escribir "Precio tostada"
	Leer precioTostada
	Escribir "Precio Zumo de naranja"
	Leer precioZumodenaranja
	
	//2. Hacer la suma para calcular el precio total del desayuno
	precioTotalDesayuno = precioCafe + precioTostada + precioZumodenaranja
	
	//3. Suponiendo que tenemos solo un billete de 10 euros, calcular cuánto nos tienen que
	//devolver
	devolucion = 10 - precioTotalDesayuno
	//--> PISTA: el coste total del desayuno puede ser mayor, igual o menor a 10 euros :-)
	si precioTotalDesayuno <= 10 Entonces
		escribir "precioTotalDesayuno: ", preciototaldesayuno 
		escribir "devolucion: ", devolucion
	SiNo
		escribir "precioTotalDesayuno: ", precioTotalDesayuno
		escribir "falta: ", devolucion
	FinSi

	//4. Mostrar el precio total del desayuno y la cantidad a devolver
	
FinAlgoritmo