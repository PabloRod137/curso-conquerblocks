Algoritmo piedra_papel_tijera
	Definir num Como Entero
	Definir persona, ordenador, nuevoJuego Como Texto
	num = 0
	persona = ""
	ordenador = ""
	nuevoJuego = "si"
	
	Mientras nuevoJuego = "si"
		
	escribir "Elige ¿Piedra, Papel o Tijera?"
	leer persona
	num = azar(3)
	si num = 0 entonces 
		Escribir "Piedra"
	SiNo
		si num = 1 Entonces
			escribir "Papel"
			escribir "ijera"
		SiNo
		FinSi
	FinSi
	Segun persona Hacer
		"Piedra":
			Si ordenador = "Piedra" Entonces
				Escribir "Yo Piedra también. Empatamos!"
			SiNo
				Si ordenador = "Papel" Entonces
					Escribir "Yo Papel!! Te gané!!"
				SiNo 
					Escribir "Yo Tijera... He perdido"
				FinSi
			FinSi
		"Papel":
			Si ordenador = "Piedra" Entonces
				Escribir "Yo Piedra... He perdido"
			SiNo
				Si ordenador = "Papel" Entonces
					Escribir "Yo Papel también. Empatamos!"
				SiNo 
					Escribir "Yo Tijera!! Te gané!!"
				FinSi
			FinSi
		"Tijera":
			Si ordenador = "Piedra" Entonces
				Escribir "Yo Piedra!! Te gané!!"
			SiNo
				Si ordenador = "Papel" Entonces
					Escribir "Yo Papel... He perdido"
				SiNo 
					Escribir "Yo Tijera también. Empatamos!"
				FinSi
			FinSi
		De Otro Modo:
			Escribir "Eh!! Eso no vale!"
	FinSegun
	//c. Preguntar si quiere jugar otra vez
	Escribir "¿Quieres jugar otra vez? Si | No"
	Leer nuevoJuego
	
	
	
FinMientras

FinAlgoritmo
