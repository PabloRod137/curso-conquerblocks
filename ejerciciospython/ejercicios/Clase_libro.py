#crear una clase con libro, autor, año y genero
class Libro:
    def __init__(self, titulo, autor, anio, genero):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.genero = genero

    def mostrar_informacion(self):
        print(f"Título: {self.titulo}, Autor: {self.autor}, Año: {self.anio}, Género: {self.genero}")

# Crear varios objetos de la clase Libro
libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967, "Realismo mágico")
libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", 1605, "Novela")
libro3 = Libro("1984", "George Orwell", 1949, "Distopía")   
# Mostrar la información de cada libro
libro1.mostrar_informacion()
libro2.mostrar_informacion()
libro3.mostrar_informacion()
