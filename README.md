# Registro de mascotas

Este proyecto contiene dos versiones de un programa para registrar y mostrar
información de mascotas: una desarrollada con programación tradicional y otra
con programación orientada a objetos.

## Estructura

```text
programacion_tradicional/
└── tradicional.py
programacion_poo/
├── main.py
└── mascota.py
```

## Requisitos

- Python 3.8 o posterior
- No requiere dependencias externas

## Ejecución

Desde la carpeta raíz del proyecto:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

El programa tradicional solicita por teclado el nombre, la especie y la edad
de una mascota, y muestra la información ingresada. El programa orientado a
objetos crea dos objetos de la clase `Mascota`, muestra sus datos y presenta
un sonido de acuerdo con la especie.

## Sistema modular de restaurante

**Estudiante:** Steven Isaias Ostaiza Caicedo

Este sistema de consola representa un restaurante, registra platos y bebidas
como productos, guarda datos básicos de clientes y muestra la información
organizada. La clase `Restaurante` administra las listas de productos y
clientes.

### Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

- `modelos/producto.py` define el producto con nombre, categoría y precio.
- `modelos/cliente.py` define el cliente con nombre y teléfono.
- `servicios/restaurante.py` registra y muestra productos y clientes.
- `main.py` crea objetos, los registra y ejecuta la demostración.

### Ejecución

Desde la raíz del repositorio, ejecute:

```bash
python restaurante_app/main.py
```

### Reflexión

Modularizar permite que cada archivo tenga una responsabilidad clara y facilita
encontrar, probar y mantener el código. Las importaciones conectan los modelos
con el servicio y el punto de entrada sin mezclar sus funciones.
