#crear una contraseña
Contraseña = "200385" #contraseña correct
#pedir al usuario que introduzca la contraseña
Contraseña_usuario = input("Introduce la contraseña: ") #contraseña incorrecta
#crear un bucle que se repita hasta que el usuario introduzca la contraseña correcta
while Contraseña_usuario != Contraseña:
    #si la contraseña es incorrecta, decirle que lo es
    print("Contraseña incorrecta")
    #pedir al usuario que introduzca la contraseña
    Contraseña_usuario = input("Introduce la contraseña: ")
 
#si es correcta, decirle que lo es
print("Contraseña correcta")
#si no es correcta decirle que lo es