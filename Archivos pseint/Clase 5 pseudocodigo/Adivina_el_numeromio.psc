Algoritmo Adivina_el_numero
	definir numOrdenador, intentos Como Entero
	Definir respuesta como texto
	Definir acierto Como Logico
	acierto = Falso
	respuesta = ""
	
	numOrdenador = 0
	intentos = 0
	Escribir "¿A que adivino el numero que elijas? Piensa un numero entre 0 y 10"
	
	Esperar 5 Segundos
	
	Repetir 
		numOrdenador = azar (11)
		Escribir "Tu numero es el " numOrdenador " ¿Si o no?"
		leer respuesta
		si respuesta = "Si" Entonces
			acierto = Verdadero
		sino 
			Escribir "Fallé, intentemoslo de nuevo"
		FinSi
		intentos = intentos + 1
	Hasta Que (acierto = verdadero) o (intentos = 5)
	
	si acierto = Verdadero Entonces
		Escribir "¡Acerte! Yo gano" "¡Y lo he hecho en " intentos " intentos!"
	sino 
		Escribir "Vaya... A la proxima te gano"
	FinSi
FinAlgoritmo
