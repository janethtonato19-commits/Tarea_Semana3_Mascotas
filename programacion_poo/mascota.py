class Mascota:

    def __init__(self, nombre, especie, edad):

        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):

        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    def hacer_sonido(self):

        if self.especie.lower() == "perro":
            print(self.nombre, "hace: ¡Guau, guau!")

        elif self.especie.lower() == "gato":
            print(self.nombre, "hace: ¡Miau!")

        elif self.especie.lower() in ("ave", "pajaro", "pájaro"):
            print(self.nombre, "hace: ¡Pío, pío!")

        else:
            print(self.nombre, "hace un sonido característico de su especie.")