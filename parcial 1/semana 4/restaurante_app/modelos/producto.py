"""
Módulo producto.py
Define la clase Producto, que representa un plato, bebida o postre del restaurante.
"""


class Producto:
    """Representa un producto disponible en el menú del restaurante."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        disponible: bool = True,
    ) -> None:
        """Inicializa un producto con su código, nombre, categoría, precio y disponibilidad."""
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = round(precio, 2)
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza el estado de disponibilidad del producto en cocina."""
        self.disponible = disponible

    def aplicar_descuento(self, porcentaje: float) -> None:
        """Aplica un descuento porcentual válido al precio del producto."""
        if 0 < porcentaje < 100:
            self.precio = round(self.precio * (1 - porcentaje / 100), 2)
        else:
            print(f"[{self.nombre}] El porcentaje de descuento debe estar entre 0 y 100.")

    def mostrar_detalle(self) -> str:
        """Devuelve una descripción detallada del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return (
            f"Código: {self.codigo} | Producto: {self.nombre} | "
            f"Categoría: {self.categoria} | Precio: ${self.precio:.2f} | Estado: {estado}"
        )

    def __str__(self) -> str:
        """Representación en texto legible del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado}]"
