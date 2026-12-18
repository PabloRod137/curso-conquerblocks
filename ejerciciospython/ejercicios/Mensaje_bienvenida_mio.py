#Pedir nombre de usuario

nombre = input("¿Como te llamas?")

#mensaje de boinevenida reformateado
lenguaje = "python"
nombre = nombre.replace("." , "")
mensaje = "Hola "+ nombre.title() + ", estas usando " + lenguaje.title() + " "
#
#imprimimos mensaje

print(mensaje)

