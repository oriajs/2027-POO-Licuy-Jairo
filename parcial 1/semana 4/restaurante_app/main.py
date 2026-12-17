"""
Punto de entrada principal del sistema básico de gestión de restaurante.
Demuestra la creación de objetos, el uso de importaciones entre módulos
y la interacción entre modelos y servicios.
"""

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    """Función principal que ejecuta la demostración del sistema."""
    # 1. Crear el servicio principal (Restaurante)
    restaurante = Restaurante(
        nombre="Restaurante Sabores Amazónicos Originales",
        direccion="Av. Amazonas y Olmedo, Tena",
    )

    # 2. Crear objetos Producto (platos, bebidas y postres)
    producto_1 = Producto("P01", "Maito de Tilapia", "Plato fuerte", 7.50)
    producto_2 = Producto("P02", "Seco de Pollo", "Plato fuerte", 5.00)
    producto_3 = Producto("B01", "Jugo de Naranjilla", "Bebida", 1.75)
    producto_4 = Producto("D01", "Flan de Piña", "Postre", 2.50, disponible=False)

    # Aplicar un descuento de promoción a uno de los platos
    producto_2.aplicar_descuento(10)  # 10% de descuento -> $4.50

    # 3. Registrar los productos en el menú del restaurante
    restaurante.registrar_producto(producto_1)
    restaurante.registrar_producto(producto_2)
    restaurante.registrar_producto(producto_3)
    restaurante.registrar_producto(producto_4)

    # 4. Crear objetos Cliente y registrarlos en el restaurante
    cliente_1 = Cliente("1600451234", "María Gómez", mesa=3)
    cliente_2 = Cliente("1600987654", "Carlos Pérez", mesa=5)

    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # 5. Mostrar resumen general del restaurante y menú disponible
    print("=== Estado General del Sistema ===")
    print(restaurante)
    restaurante.mostrar_menu()

    # 6. Registrar pedidos de los clientes usando el servicio Restaurante
    print("\n=== Registro de Pedidos ===")
    restaurante.tomar_pedido("1600451234", "P01")
    restaurante.tomar_pedido("1600451234", "B01")
    restaurante.tomar_pedido("1600987654", "P02")
    restaurante.tomar_pedido("1600987654", "D01")  # Producto agotado (validación)

    # Habilitar nuevamente el postre y volver a tomar el pedido
    producto_4.cambiar_disponibilidad(True)
    restaurante.tomar_pedido("1600987654", "D01")

    # 7. Mostrar detalle individual de un producto y resumen de clientes
    print("\n=== Detalle de Producto Destacado ===")
    print(producto_1.mostrar_detalle())

    restaurante.mostrar_clientes()

    # 8. Mostrar representación __str__() de cada cliente y estado final del restaurante
    print("=== Resumen Rápido (__str__) ===")
    print(cliente_1)
    print(cliente_2)
    print(restaurante)


if __name__ == "__main__":
    main()
