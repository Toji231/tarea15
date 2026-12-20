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
