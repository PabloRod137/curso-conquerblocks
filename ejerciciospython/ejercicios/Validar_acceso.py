# Ejercicio 1: Validar acceso a un sitio web
#Supongamos que eres un administrador de sistemas y necesitas validar el acceso de los usuarios 
#a un sitio web. Crea un script que verifique si el nombre de usuario y la contraseña ingresados son 
#correctos y permita el acceso solo si ambos son correctos.

#creamos una lista con nombres de usuario y contraseñas
usuarios = ["admin", "user1", "user2"]
contraseñas = ["admin123", "user123", "user456"]

#Pedimos por pantalla usuario y contraseña
usuario = input("Ingrese su nombre de usuario: ")
contraseña = input("Ingrese su contraseña: ")   

#comprobar si el usuario y la contraseña son correctos
if usuario in usuarios and contraseña in contraseñas: 
    print("Acceso permitido")
elif usuario in usuarios and contraseña not in contraseñas:
    print("Contraseña incorrecta")
    #volver a pedir que ingrese el usuario y la contraseña
    
elif usuario not in usuarios and contraseña in contraseñas:
    print("Usuario incorrecto")
elif usuario not in usuarios and contraseña not in contraseñas:
    print("Usuario y contraseña incorrectos")
#volver a pedir que ingrese el usuario y la contraseña
else:
    print("Acceso denegado")
    