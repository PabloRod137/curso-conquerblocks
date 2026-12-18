Algoritmo gimnasio_mio
	definir turno como texto
	definir horas, tarifa como entero
	horas = 0
	tarifa = 0
	escribir "¿que turno quieres? opciones mañanas o tardes"
	leer turno
	escribir "¿cuantas horas vas a asistir? opciones: 1, 2, 3 o mas"
	leer horas
	segun turno hacer
		"mañanas":
			si horas = 1 entonces 
				tarifa = 10
			SiNo
				si horas = 2 Entonces
					tarifa = 20
				SiNo
				tarifa = 30
			FinSi
		FinSi
		
		"tardes":
			si horas = 1 Entonces
				tarifa = 20
			SiNo
				si horas = 2 Entonces
					tarifa = 30
				SiNo
					tarifa = 40
				FinSi
				
						
			FinSi
	FinSegun		
			
	escribir "El precio para " horas " horas y " turno " es de " tarifa " euros. Gracias"
			
	
FinAlgoritmo
