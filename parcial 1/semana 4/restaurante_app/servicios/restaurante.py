"""
Módulo restaurante.py
Define la clase Restaurante, encargada de gestionar los productos y clientes del sistema.
"""

from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Servicio principal que administra el menú de productos, clientes y pedidos."""

    def __init__(self, nombre: str, direccion: str) -> None:
        """Inicializa el restaurante con sus datos y listas vacías de menú y clientes."""
        self.nombre = nombre
        self.direccion = direccion
        self.menu: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        """Registra un nuevo producto en el menú si su código no existe."""
        if self.buscar_producto_por_codigo(producto.codigo) is not None:
            print(f"Ya existe un producto registrado con el código '{producto.codigo}'.")
            return

        self.menu.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un cliente en el sistema si su identificación no está duplicada."""
        if self.buscar_cliente_por_cedula(cliente.cedula) is not None:
            print(f"Ya existe un cliente registrado con el ID '{cliente.cedula}'.")
            return

        self.clientes.append(cliente)

    def buscar_producto_por_codigo(self, codigo: str) -> Producto | None:
        """Busca y devuelve un producto del menú según su código."""
        for producto in self.menu:
            if producto.codigo == codigo:
                return producto
        return None

    def buscar_cliente_por_cedula(self, cedula: str) -> Cliente | None:
        """Busca y devuelve un cliente registrado según su cédula o ID."""
        for cliente in self.clientes:
            if cliente.cedula == cedula:
                return cliente
        return None

    def tomar_pedido(self, cedula_cliente: str, codigo_producto: str) -> None:
        """Asigna un producto del menú al pedido de un cliente registrado."""
        cliente = self.buscar_cliente_por_cedula(cedula_cliente)
        if cliente is None:
            print(f"No se encontró un cliente con ID '{cedula_cliente}'.")
            return

        producto = self.buscar_producto_por_codigo(codigo_producto)
        if producto is None:
            print(f"No se encontró un producto con código '{codigo_producto}'.")
            return

        if cliente.agregar_al_pedido(producto):
            print(f"Pedido registrado: {producto.nombre} -> {cliente.nombre} (Mesa {cliente.mesa}).")

    def mostrar_menu(self) -> None:
        """Muestra en consola todos los productos registrados en el menú."""
        print(f"\n=== Menú de {self.nombre} ===")
        if not self.menu:
            print("No hay productos registrados en el menú.")
            return

        for producto in self.menu:
            print(f"  {producto}")

    def mostrar_clientes(self) -> None:
        """Muestra en consola los clientes registrados y el detalle de sus pedidos."""
        print(f"\n=== Clientes y Pedidos en {self.nombre} ===")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(cliente.mostrar_resumen_pedido())
            print("-" * 45)

    def __str__(self) -> str:
        """Representación en texto general del estado del restaurante."""
        return (
            f"{self.nombre} ({self.direccion}) | "
            f"Productos en menú: {len(self.menu)} | Clientes atendidos: {len(self.clientes)}"
        )
