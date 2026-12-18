# pedir tiempos de cada finalista
Tiempo_Kimberley = input("Introduce el tiempo de Kimberley Bos: ")
Tiempo_Hannah = input("Introduce el tiempo de Hannah Neise: ")
Tiempo_Jackie = input("Introduce el tiempo de Jackie Narracot: ")
#conertir los numeros a minutos, segundosy centesimas
minutos_kimberley, segundos_kimberley, centesimas_kimberley = Tiempo_Kimberley.split(" ")
minutos_hannah, segundos_hannah, centesimas_hannah = Tiempo_Hannah.split(" ")
minutos_jackie, segundos_jackie, centesimas_jackie = Tiempo_Jackie.split(" ")
#calcular la velocidad media de cada una
velocidad_kimberley = 100.0 / (float(minutos_kimberley) * 60 + float(segundos_kimberley) + float(centesimas_kimberley) * 0.01)
velocidad_hannah = 100.0 / (float(minutos_hannah) * 60 + float(segundos_hannah) + float(centesimas_hannah) * 0.01)      
velocidad_jackie = 100.0 / (float(minutos_jackie) * 60 + float(segundos_jackie) + float(centesimas_jackie) * 0.01)
#imprimir los resultados        
print("La velocidad media de Kimberley Bos fue de ", velocidad_kimberley, " metros por segundo")
print("La velocidad media de Hannah Neise fue de ", velocidad_hannah, " metros por segundo")
print("La velocidad media de Jackie Narracott fue de ", velocidad_jackie, " metros por segundo")
#comparar las velocidades y determinar la ganadora  
if velocidad_kimberley > velocidad_hannah and velocidad_kimberley > velocidad_jackie:
    print("La ganadora es Kimberley Bos")
elif velocidad_hannah > velocidad_kimberley and velocidad_hannah > velocidad_jackie:    
    print("La ganadora es Hannah Neise")
elif velocidad_jackie > velocidad_kimberley and velocidad_jackie > velocidad_hannah:
    print("La ganadora es Jackie Narracott")
elif velocidad_kimberley == velocidad_hannah and velocidad_kimberley == velocidad_jackie:
    print("Las tres finalistas han empatado")
elif velocidad_kimberley == velocidad_hannah:           
    print("Han empatado Kimberley Bos y Hannah Neise")
elif velocidad_kimberley == velocidad_jackie:       
    print("Han empatado Kimberley Bos y Jackie Narracott")
elif velocidad_hannah == velocidad_jackie:
    print("Han empatado Hannah Neise y Jackie Narracott")
#fin del programa

