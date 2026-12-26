class Cliente:
    """Almacena los datos básicos de un cliente."""

    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self):
        return f"{self.nombre} - Telefono: {self.telefono}"
