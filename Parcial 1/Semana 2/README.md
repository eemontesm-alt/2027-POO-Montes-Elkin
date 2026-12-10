# Semana 2: Introducción a la Programación Orientada a Objetos en Python

**Estudiante:** Elkin Elifonso Montes Macay  
**Asignatura:** Programación Orientada a Objetos (POO)  
**Parcial / Semana:** Parcial 1 — Semana 2  

---

## Descripción

En esta práctica se implementa el archivo `modelo_producto_poo.py`, que modela un producto dentro de un inventario básico mediante la clase `Producto`.

### Clase `Producto`

- **Atributos:**
  - `nombre`: nombre del producto.
  - `categoria`: categoría a la que pertenece.
  - `precio`: precio unitario.
  - `_stock`: cantidad disponible en inventario (atributo protegido por convención).
- **Métodos:**
  - `mostrar_detalle()`: imprime el nombre, la categoría, el precio formateado y el stock disponible.
  - `vender(cantidad)`: descuenta del stock la cantidad vendida si hay disponibilidad suficiente y muestra el total de la venta.
  - `reabastecer(cantidad)`: incrementa el stock cuando la cantidad ingresada es mayor que cero.

---

## Estructura

```text
Semana 2/
├── modelo_producto_poo.py
└── README.md
```

---

## Cómo ejecutar

Desde la carpeta `Parcial 1/Semana 2`:

```bash
python modelo_producto_poo.py
```
