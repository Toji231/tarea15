from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    # Se crea el restaurante y algunos objetos para demostrar el sistema.
    restaurante = Restaurante("Sabores de Casa")

    producto_1 = Producto("Locro de papa", "Plato principal", 4.50)
    producto_2 = Producto("Jugo de naranjilla", "Bebida", 1.75)
    cliente_1 = Cliente("Ana Perez", "0991234567")
    cliente_2 = Cliente("Luis Gomez", "0987654321")

    # El servicio centraliza el registro y la presentación de información.
    restaurante.registrar_producto(producto_1)
    restaurante.registrar_producto(producto_2)
    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    print(f"=== Sistema de {restaurante.nombre} ===")
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
