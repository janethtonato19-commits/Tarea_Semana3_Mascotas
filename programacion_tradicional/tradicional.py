def registrar_mascota(numero):
    print("\nREGISTRO DE MASCOTA", numero)

    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    print("\n--- INFORMACION DE LA MASCOTA ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


print("SISTEMA DE GESTION DE MASCOTAS")

nombre1, especie1, edad1 = registrar_mascota(1)
nombre2, especie2, edad2 = registrar_mascota(2)

print("\n===== MASCOTAS REGISTRADAS =====")

mostrar_mascota(nombre1, especie1, edad1)
mostrar_mascota(nombre2, especie2, edad2)
