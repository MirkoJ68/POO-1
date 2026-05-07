class Alumno:
    def __init__(self, nombre, apellido, edad, curso):
        self.nombre = nombre.title()
        self.apellido = apellido.title()
        self.edad = edad
        self.curso = curso.title()

    def programar(self):
        print(f"El alumno {self.nombre} esta programando")


nombre = input("Ingrese el nombre: ")
apellido = input("Ingrese el apellido: ")
edad = input("Ingrese la edad: ")
curso = input("Ingrese el curso: ")

alumno1 = Alumno(nombre, apellido, edad, curso)
alumno1.programar()
