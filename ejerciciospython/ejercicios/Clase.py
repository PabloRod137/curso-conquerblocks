#En uno de los cursos se ha dividido a una clase en dos grupos A y B. Para mezclar a los alumnos
#lo mejor posible se ha asignado a todas las chicas con nombres empezando por la letra E hasta la
#M en el grupo A y el resto en el B. A los chicos con nombres empezando por la letra A hasta la H y
#R hasta la Z se les ha asignado al grupo A también, el resto están en el B.
#Crea un script que pregunte al usuario si es chica o chico y el nombre. El script debe mostrar por
#pantalla el grupo que le corresponde a ese alumno.ç

#pedir genero y nombre
genero = input("¿Es chico o chica? Por favor, indique su genero: ").strip().upper()
nombre = input("Por favor, indique su nombre: ").strip().upper()    

nombre_chicas_A = "EFGHIJKLM"  # Letras E a M

nombre_chicos_A = "ABCDEFGHRSTUVWXYZ"

#definir grupos
grupo = ""
if genero.lower() == "chico":
    if nombre[0].upper() in nombre_chicos_A:
        grupo = "A"
    else:
        grupo = "B"
elif genero.lower() == "chica":
    if nombre[0].upper() in nombre_chicas_A:
        grupo = "A"
    else:
        grupo = "B"
else:
     grupo = "No se ha podido determinar el grupo, por favor, revise los datos introducidos."

#mostrar grupo
print(f"El grupo que le corresponde es el grupo {grupo}.")  
