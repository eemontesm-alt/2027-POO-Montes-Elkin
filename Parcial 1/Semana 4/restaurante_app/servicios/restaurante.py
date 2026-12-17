"""
Módulo restaurante.py
Define la clase Restaurante en la capa de servicios, encargada de
gestionar los productos, los clientes y la asignación de pedidos.
"""


class Restaurante:
    """Servicio principal que administra los productos y clientes del restaurante."""

    def __init__(self, nombre, direccion):
        """
        Constructor de la clase Restaurante.
        Inicializa los datos del local y las colecciones de productos y clientes.
        """
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Registra un objeto Producto en el menú del restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """Registra un objeto Cliente en el sistema del restaurante."""
        self.clientes.append(cliente)

    def buscar_producto_por_codigo(self, codigo):
        """Busca y devuelve un producto por su código, o None si no existe."""
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def asignar_pedido(self, cliente, codigo_producto):
        """
        Asocia un producto disponible del menú al cliente indicado
        y muestra el resultado de la operación.
        """
        producto = self.buscar_producto_por_codigo(codigo_producto)
        if producto is None:
            print(f"No se encontró el producto con código '{codigo_producto}'.")
            return

        if cliente.agregar_pedido(producto):
            print(f"Pedido registrado: {cliente.nombre} pidió '{producto.nombre}'.")
        else:
            print(
                f"No se pudo registrar '{producto.nombre}' para {cliente.nombre} "
                f"(producto agotado)."
            )

    def mostrar_menu(self):
        """Muestra en consola todos los productos registrados en el menú."""
        print(f"\n--- Menú de {self.nombre} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return

        for producto in self.productos:
            print(f"  {producto}")

    def mostrar_clientes(self):
        """Muestra en consola los clientes registrados junto con sus pedidos."""
        print(f"\n--- Clientes Registrados en {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(cliente)
            cliente.mostrar_pedidos()
            print("-" * 45)

    def __str__(self):
        """Devuelve un resumen general del restaurante."""
        return (
            f"Restaurante '{self.nombre}' ({self.direccion}) | "
            f"Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
        )
