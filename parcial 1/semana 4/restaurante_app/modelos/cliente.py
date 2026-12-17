"""
Módulo cliente.py
Define la clase Cliente, que representa a una persona atendida en el restaurante.
"""

from modelos.producto import Producto


class Cliente:
    """Representa a un cliente del restaurante y los productos de su pedido."""

    def __init__(self, cedula: str, nombre: str, mesa: int) -> None:
        """Inicializa un cliente con su identificación, nombre, número de mesa y pedido vacío."""
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa
        self.pedido: list[Producto] = []

    def agregar_al_pedido(self, producto: Producto) -> bool:
        """Agrega un producto al pedido del cliente si se encuentra disponible."""
        if not producto.disponible:
            print(
                f"No se pudo agregar '{producto.nombre}' al pedido de {self.nombre}: producto agotado."
            )
            return False

        self.pedido.append(producto)
        return True

    def calcular_total(self) -> float:
        """Calcula el valor total a pagar por los productos del pedido."""
        total = sum(producto.precio for producto in self.pedido)
        return round(total, 2)

    def mostrar_resumen_pedido(self) -> str:
        """Genera un resumen organizado con los productos solicitados y el total."""
        encabezado = f"Cliente: {self.nombre} (ID: {self.cedula}) - Mesa {self.mesa}"
        if not self.pedido:
            return f"{encabezado}\n  Sin productos en el pedido."

        lineas = [encabezado]
        for producto in self.pedido:
            lineas.append(f"  - {producto.nombre}: ${producto.precio:.2f}")
        lineas.append(f"  Total a pagar: ${self.calcular_total():.2f}")
        return "\n".join(lineas)

    def __str__(self) -> str:
        """Representación en texto legible del cliente y su consumo actual."""
        return (
            f"{self.nombre} (ID: {self.cedula}) | Mesa: {self.mesa} | "
            f"Ítems: {len(self.pedido)} | Total: ${self.calcular_total():.2f}"
        )
