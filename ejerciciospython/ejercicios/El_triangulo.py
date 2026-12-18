#En una obra es necesario construir para el tejado de una casa una estructura triangular con tres 
#piezas. El ingeniero se pregunta si dadas la largura de las piezas que ha recibido podrá construir 
#este estructura. Crea un script que dados tres longitudes indique si podría construirse un triangulo 
#con esas piezas.
#(Pista: la suma de dos piezas tiene que ser mayor que el lado restante. Esto debe ser así para 
#todas las posibles combinaciones)

a = int(input("Introduce la longitud de la primera pieza: "))   
b = int(input("Introduce la longitud de la segunda pieza: "))
c = int(input("Introduce la longitud de la tercera pieza: "))

#Comprobamos si se puede construir el triángulo
if (a + b > c) and (a + c > b) and (b + c > a):
    print("Se puede construir un triángulo con las piezas dadas.")
else:
    print("No se puede construir un triángulo con las piezas dadas.")