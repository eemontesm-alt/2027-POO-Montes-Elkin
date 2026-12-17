"""
Módulo producto.py
Define la clase Producto, que representa un plato, bebida o postre
disponible en el restaurante.
"""


class Producto:
    """Modelo que representa un producto ofrecido en el menú del restaurante."""

    def __init__(self, codigo, nombre, categoria, precio, disponible=True):
        """
        Constructor de la clase Producto.
        Inicializa los datos principales de cada producto.
        """
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible):
        """Actualiza el estado de disponibilidad del producto."""
        self.disponible = disponible

    def aplicar_descuento(self, porcentaje):
        """Aplica un descuento porcentual válido al precio del producto."""
        if 0 < porcentaje < 100:
            self.precio -= self.precio * (porcentaje / 100)

    def __str__(self):
        """Devuelve una representación en texto legible del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return (
            f"[{self.codigo}] {self.nombre} ({self.categoria}) - "
            f"${self.precio:.2f} | {estado}"
        )
