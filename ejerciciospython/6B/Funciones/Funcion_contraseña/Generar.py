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
