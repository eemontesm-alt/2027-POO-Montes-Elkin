"""
Módulo cliente.py
Define la clase Cliente, que representa a una persona que visita
el restaurante y realiza pedidos.
"""


class Cliente:
    """Modelo que representa a un cliente del restaurante y sus pedidos."""

    def __init__(self, id_cliente, nombre, telefono, mesa=None):
        """
        Constructor de la clase Cliente.
        Inicializa los datos del cliente y su lista vacía de pedidos.
        """
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.telefono = telefono
        self.mesa = mesa
        self.pedidos = []

    def agregar_pedido(self, producto):
        """
        Agrega un objeto Producto a la lista de pedidos del cliente
        solo si el producto está disponible.
        """
        if producto.disponible:
            self.pedidos.append(producto)
            return True
        return False

    def calcular_total(self):
        """Calcula el monto total de todos los productos pedidos por el cliente."""
        return sum(producto.precio for producto in self.pedidos)

    def mostrar_pedidos(self):
        """Muestra el detalle de los productos pedidos y el total a pagar."""
        if not self.pedidos:
            print("  Sin pedidos registrados.")
            return

        for producto in self.pedidos:
            print(f"  - {producto.nombre}: ${producto.precio:.2f}")
        print(f"  Total a pagar: ${self.calcular_total():.2f}")

    def __str__(self):
        """Devuelve una representación en texto legible del cliente."""
        mesa_texto = f"Mesa {self.mesa}" if self.mesa is not None else "Para llevar"
        return (
            f"[{self.id_cliente}] {self.nombre} | "
            f"Tel: {self.telefono} | {mesa_texto}"
        )
