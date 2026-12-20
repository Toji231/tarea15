class Mascota:
    """Representa una mascota con sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Atributos que describen a cada instancia de Mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        # Muestra los atributos de esta mascota.
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")
        print("=====================================")

    def hacer_sonido(self):
        # Selecciona un sonido conocido o usa uno genérico para otras especies.
        sonidos = {
            "perro": "¡Guau, guau!",
            "gato": "¡Miau!",
            "vaca": "¡Muuu!",
            "oveja": "¡Beeee!",
        }
        sonido = sonidos.get(self.especie.strip().lower(), "¡La mascota hace un sonido!")
        print(f"{self.nombre} ({self.especie}) hace: {sonido}")
