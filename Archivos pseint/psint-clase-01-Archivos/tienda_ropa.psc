Algoritmo tienda_ropa
	definir prenda, numPrenda Como Entero
	Definir precioTotal, descuento1,descuento2, descuento3 Como Real
	prenda = 10
	numPrenda = 0
	precioTotal = 0
	descuento1 = 0.15
	descuento2 = 0.25
	descuento3 = 0.2
	
	Escribir "¿Cuantas prendas de ropa te llevas?"
	leer numprenda
	precioTotal = prenda * numPrenda
	si prenda = 1 Entonces
		precioTotal = prenda * numPrenda - descuento1
		Escribir "El precio de su compra es de: " precioTotal
		si prenda = 3 Entonces
			precioTotal = prenda * numPrenda - descuento2
			Escribir "El precio de su compra es de: " precioTotal
			si prenda > 3 Entonces
				precioTotal = prenda * numPrenda - descuento3
				Escribir "El precio de su compra es de: " precioTotal " y ademas: ¡Te llevas una prenda mas de regalo!"
			SiNo
				precioTotal = prenda * numPrenda - descuento1
			FinSi
		FinSi
	FinSi
	
	
	
	
FinAlgoritmo
