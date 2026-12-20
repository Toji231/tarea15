# Programa tradicional: registra y muestra una mascota mediante funciones.


def registrar_mascota():
    # Solicita los datos al usuario y los devuelve para su procesamiento.
    nombre = input("Nombre de la mascota: ")
    especie = input("Especie: ")
    edad = input("Edad: ")
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    # Presenta en pantalla los datos recibidos.
    print("")
    print("===== INFORMACION DE LA MASCOTA =====")
    print("Nombre : " + nombre)
    print("Especie: " + especie)
    print("Edad   : " + edad + " anio(s)")
    print("=====================================")


def main():
    # Coordina la captura de datos y su presentación.
    print("=== Registro de mascota ===")
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
