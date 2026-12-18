Algoritmo ejercicio4_mio
	definir seguidores Como Entero
	definir cuentaConquerBloqs, requisitos Como Logico
	definir pais como texto
	seguidores = 0
	cuentaConquerBloqs = falso
	pais = " "
	requisitos = Falso
	escribir "¿cuantos seguidores tienes?"
	leer seguidores
	escribir "¿sigues la cuenta de conquer bloqs? verdadero o falso"
	leer cuentaConquerBloqs
	Escribir "¿de que pais eres?"
	leer pais
	
	si (seguidores > 1000) y (cuentaConquerBloqs = verdadero) Entonces
		si (pais = "italia") o (pais = "alemania") o (pais = "francia") Entonces
			requisitos = Verdadero
			sino requisitos = falso
		FinSi
	FinSi
	si requisitos = verdadero Entonces
		escribir "bienvenido al concurso"
		sino  
			escribir "Lo siento, no cumple los requisitosuisitos para participar"
		FinSi

FinAlgoritmo
