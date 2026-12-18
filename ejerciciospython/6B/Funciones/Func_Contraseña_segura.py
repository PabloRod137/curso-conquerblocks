"""Crea un script que solicite una contraseña, analice si es segura y si no lo es
sugiera una nueva contraseña. Para ello puedes crear un script validador.py
que contenga una funcion validar_contrasena que reciba una cadena y
verifique si cumple con los requisitos mínimos de una contraseña segura
(por ejemplo, longitud mínima, presencia de letras mayúsculas, letras
minúsculas, números y caracteres especiales). La función debe devolver un
valor booleano que indique si la contraseña es válida o no. Por otro lado
puedes crear otro script creador.py con una función llamada
generar_contrasena que genere contraseñas seguras de forma aleatoria. La
función debe permitir especificar la longitud de la contraseña y qué tipos de
caracteres deben incluirse (por ejemplo, letras mayúsculas, letras
minúsculas, números y caracteres especiales).
(Para el generador de contraseñas puedes probar a usar los modulos
random y string)"""

validar_contrasena = False
def validar_contrasena(contrasena):
    """Valida si la contraseña es segura."""
    if len(contrasena) < 8:
        return False
    if not any(c.isupper() for c in contrasena):
        return False
    if not any(c.islower() for c in contrasena):
        return False
    if not any(c.isdigit() for c in contrasena):
        return False
    if not any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?/" for c in contrasena):
        return False
    return True
def generar_contrasena(longitud=12, mayusculas=True, minusculas=True, numeros=True, especiales=True):
    """Genera una contraseña segura aleatoria."""
    import random
    import string

    caracteres = ""
    if mayusculas:
        caracteres += string.ascii_uppercase
    if minusculas:
        caracteres += string.ascii_lowercase
    if numeros:
        caracteres += string.digits
    if especiales:
        caracteres += "!@#$%^&*()-_=+[]{}|;:,.<>?/"
    
    if not caracteres:
        raise ValueError("Debe seleccionar al menos un tipo de carácter.")

    contrasena = ''.join(random.choice(caracteres) for _ in range(longitud))
    return contrasena

def main():
    contrasena = input("Introduce una contraseña: ")
    
    if validar_contrasena(contrasena):
        print("La contraseña es segura.")
    else:
        print("La contraseña no es segura. Generando una nueva contraseña...")
        nueva_contrasena = generar_contrasena()
        print(f"Nueva contraseña generada: {nueva_contrasena}")
if __name__ == "__main__":
    main()
# Este script valida una contraseña y genera una nueva si no es segura.