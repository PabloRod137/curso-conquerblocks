# Torres de Hanoi
def Torres_Hanoi(n, origen, destino, auxiliar):
    if n == 1:
        print(f"Mover disco 1 de {origen} a {destino}")
    else:
        Torres_Hanoi(n - 1, origen, auxiliar, destino)
        print(f"Mover disco {n} de {origen} a {destino}")
        Torres_Hanoi(n - 1, auxiliar, destino, origen)
# Ejemplo de uso
n = 5  # Número de discos
Torres_Hanoi(n, 'A', 'C', 'B')  # A es el origen, C es el destino y B es el auxiliar
# Esto imprimirá los pasos para mover los discos de la torre A a la torre C usando
