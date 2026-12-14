# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Jairo Licuy  
**Asignatura:** Programación Orientada a Objetos (Semana 3)

## Descripción del proyecto

Este proyecto implementa un sistema básico de gestión de mascotas bajo dos paradigmas distintos —Programación Tradicional y Programación Orientada a Objetos (POO)— con el objetivo de comparar cómo se estructuran los datos, la lógica y la organización del código en Python.

### Estructura del proyecto

```text
semana 3/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

### 1. Programación Tradicional (`programacion_tradicional/tradicional.py`)

Resuelve el problema de registrar y mostrar la información de una mascota utilizando únicamente **variables y funciones**, sin emplear clases ni objetos personalizados:

- `solicitar_texto()` y `solicitar_edad()`: validan la entrada de datos por teclado.
- `registrar_mascota()`: solicita nombre, especie y edad, retornando los valores almacenados en variables simples.
- `mostrar_informacion()`: recibe los datos como parámetros y los imprime de forma organizada.

Ejecución:
```bash
python programacion_tradicional/tradicional.py
```

### 2. Programación Orientada a Objetos (`programacion_poo/`)

Modela el problema aplicando **abstracción, clases, objetos, atributos y métodos**, separado en dos módulos:

- `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: importa la clase `Mascota`, crea tres objetos (`mascota_1`, `mascota_2` y `mascota_3`) y ejecuta sus métodos para mostrar la información y el sonido correspondiente de cada mascota.

Ejecución:
```bash
python programacion_poo/main.py
```

## Reflexión: diferencias entre Programación Tradicional y POO

1. **Organización de datos y comportamiento:**  
   En la programación tradicional, los datos (`nombre`, `especie`, `edad`) existen en variables independientes y deben pasarse manualmente como argumentos a cada función que los utiliza. En cambio, en la POO, los datos (atributos) y las operaciones que actúan sobre ellos (métodos) quedan encapsulados dentro de la clase `Mascota`, formando una unidad cohesiva.

2. **Abstracción y cercanía al problema real:**  
   La POO permite representar entidades del mundo real de manera natural mediante clases y objetos. Cada instancia de `Mascota` representa una mascota concreta con estado propio y comportamientos definidos (`mostrar_informacion()` y `hacer_sonido()`), lo que facilita razonar sobre el sistema.

3. **Escalabilidad y reutilización:**  
   Si el sistema creciera para manejar decenas de mascotas o incorporar nuevas características (como vacunas, peso o historial médico), en el enfoque tradicional habría que gestionar múltiples variables, listas paralelas o diccionarios y actualizar la firma de varias funciones. Con POO, basta con crear nuevas instancias de `Mascota` o ampliar la clase en `mascota.py` sin alterar la estructura general de `main.py`.

4. **Modularidad y mantenimiento:**  
   Separar la definición del modelo (`mascota.py`) de la lógica de ejecución (`main.py`) mejora la legibilidad, facilita las pruebas y hace más sencillo mantener o reutilizar la clase `Mascota` en otros programas. En programas muy pequeños y lineales, el enfoque tradicional puede resultar más directo, pero a medida que aumenta la complejidad del problema, la POO ofrece una arquitectura más ordenada y sostenible.
