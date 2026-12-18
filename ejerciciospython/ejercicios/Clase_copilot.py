# Pedir género y nombre
genero = input("¿Es chico o chica? Por favor, indique su género: ").strip().lower()
nombre = input("Por favor, indique su nombre: ").strip().upper()

# Definir rangos de letras para los grupos
nombre_chicas_A = "EFGHIJKLM"  # Letras E a M
nombre_chicos_A = "ABCDEFGHRSTUVWXYZ"  # Letras A a H y R a Z

# Validar entrada y asignar grupo
if genero == "chico":
    if nombre and nombre[0] in nombre_chicos_A:
        grupo = "A"
    else:
        grupo = "B"
elif genero == "chica":
    if nombre and nombre[0] in nombre_chicas_A:
        grupo = "A"
    else:
        grupo = "B"
else:
    grupo = "No se ha podido determinar el grupo, por favor, revise los datos introducidos."

# Mostrar grupo
print(f"El grupo que le corresponde es el grupo {grupo}.")