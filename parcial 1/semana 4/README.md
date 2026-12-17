# Taller Práctico Semana 4: Sistema Básico de Gestión de Restaurante (POO Modular)

**Estudiante:** Jairo Licuy  
**Asignatura:** Programación Orientada a Objetos (UEA - TI, Segundo Ciclo)

## Descripción del sistema

Este proyecto implementa un sistema básico de gestión para un restaurante (**Restaurante Sabores Amazónicos**) en Python utilizando **Programación Orientada a Objetos (POO)** y una arquitectura modular.

El sistema separa las entidades del dominio (productos del menú y clientes con sus pedidos) de la lógica de administración del restaurante, permitiendo registrar productos y clientes, gestionar disponibilidad y descuentos, tomar pedidos validando existencias y mostrar resúmenes organizados en consola.

## Estructura del proyecto

semana 4/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md

### Responsabilidad de cada módulo

- **`restaurante_app/modelos/producto.py`**: Define la clase `Producto`, encargada de representar un plato, bebida o postre del restaurante mediante atributos como `codigo`, `nombre`, `categoria`, `precio` y `disponible`, además de métodos para actualizar su disponibilidad, aplicar descuentos, mostrar su detalle y representarse como texto (`__str__()`).
- **`restaurante_app/modelos/cliente.py`**: Define la clase `Cliente`, que modela a un cliente del restaurante con su `cedula`, `nombre`, `mesa` y su lista `pedido`. Permite agregar productos disponibles a su pedido, calcular el total a pagar, generar el resumen del consumo y representarse mediante `__str__()`.
- **`restaurante_app/servicios/restaurante.py`**: Define la clase `Restaurante`, que centraliza las operaciones del sistema: registrar productos en el menú, registrar clientes, buscar por código o cédula, tomar pedidos conectando clientes con productos, y mostrar reportes organizados en consola.
- **`restaurante_app/main.py`**: Punto de arranque del programa. Importa las clases desde `modelos` y `servicios`, instancia los objetos, ejecuta operaciones de prueba y muestra los resultados en consola.

## Cómo ejecutar el programa

Con Python 3 instalado, ubícate en la carpeta `restaurante_app` y ejecuta:

```bash
python main.py
```

*(En Windows también puedes usar `py main.py`; desde la carpeta `semana 4` puedes ejecutar `py restaurante_app/main.py`.)*

## Reflexión sobre la modularización y separación de responsabilidades

Organizar un proyecto en módulos y separar responsabilidades entre `modelos`, `servicios` y `main.py` es fundamental para construir software limpio y mantenible. Al mantener cada clase en un archivo dedicado según su propósito, el código resulta más fácil de leer, depurar y reutilizar sin duplicar lógica. Además, si en el futuro se requiere ampliar el restaurante —por ejemplo, agregando mesas, reservas o facturación—, los cambios pueden realizarse de forma localizada en nuevos módulos o servicios sin alterar el funcionamiento base de las entidades existentes.
