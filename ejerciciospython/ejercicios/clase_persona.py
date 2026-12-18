# crear una clase llamada persona que contenga nombre, edad y profesion

# crear varios objetos de la clase persona y mostrar sus atributos

class persona:
    def __init__ (self, nombre, edad, profesion):
        self.nombre = nombre
        self.edad = edad
        self.profesion = profesion

    def mostrar_atributos(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}, Profesión: {self.profesion}")
# Crear varios objetos de la clase persona
persona1 = persona("Juan", 30, "Ingeniero")
persona2 = persona("Ana", 25, "Médico")
persona3 = persona("Luis", 40, "Arquiteto")
# Mostrar los atributos de cada objeto
persona1.mostrar_atributos()
persona2.mostrar_atributos()
persona3.mostrar_atributos()