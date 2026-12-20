from mascota import Mascota


def main():
    # Guarda los objetos creados para mostrarlos al finalizar el registro.
    mascotas = []

    for numero in range(1, 3):
        print(f"\n--- Registro de la mascota {numero} ---")
        nombre = input("Nombre: ")
        especie = input("Especie: ")
        edad = input("Edad: ")
        # Cada instancia conserva sus propios datos y comportamientos.
        mascotas.append(Mascota(nombre, especie, edad))

    # Recorre las mascotas registradas y utiliza los métodos de la clase.
    print("\n===== MASCOTAS REGISTRADAS =====")
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
