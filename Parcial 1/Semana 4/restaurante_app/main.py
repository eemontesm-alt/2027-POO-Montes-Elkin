"""
Archivo principal main.py
Punto de arranque del sistema de gestión de restaurante.
Importa los modelos y el servicio, instancia los objetos y ejecuta
las operaciones principales para demostrar su funcionamiento.
"""

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    """Coordina la creación de objetos y la demostración del sistema."""
    # 1. Crear el servicio principal del restaurante
    restaurante = Restaurante("Sabores del Pacífico", "Av. Amazonas 245")

    # 2. Crear objetos Producto (modelos)
    producto_1 = Producto("P01", "Encebollado Mixto", "Plato fuerte", 6.50)
    producto_2 = Producto("P02", "Seco de Pollo", "Plato fuerte", 5.25)
    producto_3 = Producto("P03", "Jugo Natural de Maracuyá", "Bebida", 1.75)
    producto_4 = Producto("P04", "Pastel de Tres Leches", "Postre", 3.00, disponible=False)

    # Aplicar un descuento de demostración a un producto
    producto_2.aplicar_descuento(10)

    # Agregar los productos al restaurante
    for producto in [producto_1, producto_2, producto_3, producto_4]:
        restaurante.agregar_producto(producto)

    # 3. Crear objetos Cliente (modelos)
    cliente_1 = Cliente("C01", "María López", "0991234567", mesa=4)
    cliente_2 = Cliente("C02", "Carlos Vera", "0987654321")

    # Registrar los clientes en el restaurante
    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # 4. Mostrar resumen inicial y menú del restaurante
    print("=== Sistema de Gestión de Restaurante ===")
    print(restaurante)
    restaurante.mostrar_menu()

    # 5. Registrar pedidos para los clientes
    print("\n--- Registro de Pedidos ---")
    restaurante.asignar_pedido(cliente_1, "P01")
    restaurante.asignar_pedido(cliente_1, "P03")
    restaurante.asignar_pedido(cliente_2, "P02")
    restaurante.asignar_pedido(cliente_2, "P04")  # Producto agotado

    # Habilitar el postre y volver a asignarlo
    producto_4.cambiar_disponibilidad(True)
    restaurante.asignar_pedido(cliente_2, "P04")

    # 6. Mostrar clientes registrados con sus pedidos y totales
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
