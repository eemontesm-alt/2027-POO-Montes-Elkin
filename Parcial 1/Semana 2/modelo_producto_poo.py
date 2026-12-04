class Producto:
    def __init__(self, nombre, categoria, precio, stock):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self._stock = stock

    def mostrar_detalle(self):
        print(f"Producto: {self.nombre}")
        print(f"Categoría: {self.categoria}")
        print(f"Precio: ${self.precio:.2f}")
        print(f"Stock disponible: {self._stock} unidades")
        print("-" * 35)

    def vender(self, cantidad):
        if 0 < cantidad <= self._stock:
            self._stock -= cantidad
            total = cantidad * self.precio
            print(f"Venta realizada: {cantidad} x '{self.nombre}' | Total: ${total:.2f}")
        else:
            print(f"Stock insuficiente para '{self.nombre}' (disponible: {self._stock}).")

    def reabastecer(self, cantidad):
        if cantidad > 0:
            self._stock += cantidad
            print(f"Reabastecimiento: +{cantidad} unidades de '{self.nombre}'.")


if __name__ == "__main__":
    producto_1 = Producto("Laptop Lenovo ThinkPad", "Computación", 850.00, 10)
    producto_2 = Producto("Mouse Inalámbrico Logitech", "Accesorios", 25.50, 30)

    producto_1.mostrar_detalle()
    producto_2.mostrar_detalle()

    producto_1.vender(2)
    producto_2.vender(5)

    producto_1.mostrar_detalle()
    producto_2.mostrar_detalle()

    producto_1.reabastecer(4)
    producto_1.mostrar_detalle()
