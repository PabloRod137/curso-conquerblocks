Algoritmo Desayuno
	//1. Preguntar por el precio del café, de la tostada y del zumo de naranja
	definir precioCafe, precioTostada, precioZumo Como Real
	definir precioTotalDesayuno como real
	definir  billete Como Real
	Definir devuelto Como Real
	precioCafe = 0
	precioTostada = 0
	precioZumo = 0
	precioTotalDesayuno = 0
	billete = 10
	escribir "precio Cafe"
	Leer precioCafe
	Escribir "precio Tostada"
	Leer precioTostada
	Escribir "precio Zumo"
	Leer precioZumo
	
	//2. Hacer la suma para calcular el precio total del desayuno
	precioTotalDesayuno = precioCafe + precioTostada + precioZumo
	Escribir "Precio total desayuno = "
	Escribir precioTotalDesayuno
	
	devuelto = billete - precioTotalDesayuno
	
	//3. Suponiendo que tenemos solo un billete de 10 euros, calcular cuánto nos tienen que
	//devolver
	//--> PISTA: el coste total del desayuno puede ser mayor, igual o menor a 10 euros :-)
	si precioTotalDesayuno <= 10 Entonces
		Escribir "vuelta " , devuelto	
	SiNo
		Escribir "falta dinero"
	
	FinSi
	
	//4. Mostrar el precio total del desayuno y la cantidad a devolver
	
FinAlgoritmo
