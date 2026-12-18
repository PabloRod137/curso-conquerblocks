#dar una bienvenida personalizada si es el administrador

#pedir al usuario su nombre
nombre = input("¿Cuál es tu nombre?")  
administrador = "alejandro" #nombre del administrador

#comprobar si el nombre es igual que el nombre del administrador
if nombre.lower() == "alejandro":   
    print("Bienvenido administrador")
else:
    print("Bienvenido " + nombre.title())