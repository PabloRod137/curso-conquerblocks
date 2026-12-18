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

