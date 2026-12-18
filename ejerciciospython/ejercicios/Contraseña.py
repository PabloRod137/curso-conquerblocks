#Por motivos de seguridad una contraseña debe tener una vocal en minúscula, dos símbolos
#especiales diferentes (pueden ser solo * o #). Dada una contraseña ingresada por el usuario,
#comprueba si es una contraseña segura e indícalo por pantalla.

#Ejemplo de contraseña segura: "Hola*#"
contraseña = input("Introduce una contraseña: ")
#inicializar variables  
vocales = "aeiou" #vocales en minuscula
  
simbolo = "*"
simbolo2 = "#"

#comprobar si la contraseña tiene una vocal en minuscula y dos simbolos especiales
if (any(i in vocales for i in contraseña) and contraseña.count(simbolo) >= 1 and contraseña.count(simbolo2) >= 1):
    print("La contraseña es segura")        
else:
    print("La contraseña no es segura") 
    
