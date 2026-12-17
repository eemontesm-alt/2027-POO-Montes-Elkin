# Semana 4: Organización Modular de un Proyecto Python con POO (Sistema de Restaurante)

**Estudiante:** Elkin Elifonso Montes Macay  
**Asignatura:** Programación Orientada a Objetos (POO)  
**Parcial / Semana:** Parcial 1 — Semana 4  

---

## Descripción del sistema desarrollado

Se desarrolló un sistema básico de gestión de restaurante en Python aplicando Programación Orientada a Objetos y una arquitectura modular. El sistema permite administrar productos del menú (platos, bebidas y postres), registrar clientes, controlar la disponibilidad de productos, aplicar descuentos, asignar pedidos y calcular el total a pagar por cliente.

En todas las clases principales se implementa el constructor `__init__()`, atributos propios del dominio, métodos de gestión y el método especial `__str__()` para representar los objetos de manera clara en consola.

---

## Estructura del proyecto

```text
Semana 4/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidad de cada módulo

- **`restaurante_app/modelos/producto.py`**: contiene la clase `Producto`, encargada de modelar cada artículo del menú (`codigo`, `nombre`, `categoria`, `precio`, `disponible`) y sus operaciones propias (`cambiar_disponibilidad()`, `aplicar_descuento()`, `__str__()`).
- **`restaurante_app/modelos/cliente.py`**: contiene la clase `Cliente`, encargada de modelar a los clientes del restaurante (`id_cliente`, `nombre`, `telefono`, `mesa`, `pedidos`) y gestionar sus pedidos (`agregar_pedido()`, `calcular_total()`, `mostrar_pedidos()`, `__str__()`).
- **`restaurante_app/servicios/restaurante.py`**: contiene la clase `Restaurante`, que centraliza la lógica de administración del sistema (`agregar_producto()`, `registrar_cliente()`, `buscar_producto_por_codigo()`, `asignar_pedido()`, `mostrar_menu()`, `mostrar_clientes()`, `__str__()`).
- **`restaurante_app/main.py`**: punto de entrada del programa. Importa las clases desde `modelos` y `servicios`, crea instancias de prueba y ejecuta las operaciones principales en consola.

---

## Cómo ejecutar el programa

Desde la carpeta `Parcial 1/Semana 4/restaurante_app`:

```bash
python main.py
```

También puede ejecutarse desde la raíz del repositorio:

```bash
python "Parcial 1/Semana 4/restaurante_app/main.py"
```

---

## Reflexión sobre la modularización y la separación de responsabilidades

Modularizar un proyecto de software y separar responsabilidades entre `modelos`, `servicios` y un punto de arranque (`main.py`) hace que el código sea mucho más claro, ordenado y fácil de mantener. Cuando cada archivo cumple un rol específico —los modelos representan los datos y comportamientos propios de cada entidad, los servicios coordinan las operaciones del negocio y `main.py` solo inicia la ejecución—, resulta más sencillo localizar errores, reutilizar clases en otros contextos y ampliar el sistema en el futuro sin afectar el resto de módulos.
