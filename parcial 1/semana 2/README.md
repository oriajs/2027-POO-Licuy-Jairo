# Tarea Semana 2: Modelado de un Automóvil con POO

Esta tarea aplica los fundamentos de la **Programación Orientada a Objetos (POO)** en Python mediante la representación de un objeto del mundo real (`Automovil`) usando una clase, sus atributos, métodos y la creación de múltiples instancias independientes.

## Archivo principal

- [`automovil.py`](automovil.py): Contiene la definición de la clase `Automovil` y la función `main()` con una demostración práctica de su uso.

## Diseño de la clase `Automovil`

### Atributos

Al instanciar un `Automovil` mediante `__init__(self, marca: str, modelo: str, anio: int, color: str)`, se inicializan los siguientes atributos:

| Atributo | Tipo | Valor inicial | Descripción |
| :--- | :--- | :--- | :--- |
| `marca` | `str` | Parámetro | Marca del automóvil. |
| `modelo` | `str` | Parámetro | Modelo del automóvil. |
| `anio` | `int` | Parámetro | Año de fabricación. |
| `color` | `str` | Parámetro | Color del vehículo. |
| `encendido` | `bool` | `False` | Estado del motor (`True` encendido, `False` apagado). |
| `velocidad_actual` | `int` | `0` | Velocidad actual del vehículo en km/h. |

### Métodos

- **`encender()`**: Cambia `encendido` a `True` si el motor estaba apagado; en caso contrario, informa que ya se encuentra encendido.
- **`acelerar(incremento: int)`**: Aumenta `velocidad_actual` según el `incremento` indicado, validando que el motor esté encendido y que `incremento > 0`.
- **`frenar(decremento: int)`**: Reduce `velocidad_actual` sin permitir valores negativos (`max(0, ...)`), validando que `decremento > 0` y que el automóvil no esté ya detenido.
- **`apagar()`**: Apaga el motor (`encendido = False`) únicamente si está encendido y la velocidad es `0` km/h.
- **`mostrar_estado()`**: Imprime en consola los datos generales del automóvil junto con el estado del motor (`Encendido` o `Apagado`) y su velocidad actual.

## Demostración en `main()`

La función `main()` instancia y opera dos objetos independientes de la clase `Automovil`:

1. `auto_1`: `Automovil("Toyota", "Corolla", 2024, "Blanco")`
   - Muestra su estado inicial, intenta acelerar con el motor apagado (validación), enciende el motor, acelera dos veces, frena parcialmente y muestra su estado final.
2. `auto_2`: `Automovil("Chevrolet", "Spark", 2022, "Rojo")`
   - Muestra su estado inicial, enciende el motor, acelera a 50 km/h, frena por completo hasta 0 km/h, apaga el motor y muestra su estado final.

## Cómo ejecutar

Asegúrate de tener Python 3 instalado y ejecuta desde esta carpeta:

```bash
python automovil.py
```
