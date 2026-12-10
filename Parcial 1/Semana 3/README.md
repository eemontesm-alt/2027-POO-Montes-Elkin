# Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Elkin Elifonso Montes Macay  
**Asignatura:** Programación Orientada a Objetos (POO)  
**Parcial / Semana:** Parcial 1 — Semana 3  

---

## Descripción de los programas desarrollados

El proyecto resuelve el mismo problema —registrar y mostrar la información básica de una mascota (`nombre`, `especie` y `edad`)— utilizando dos paradigmas distintos en Python:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**  
   Implementa el sistema mediante funciones independientes, variables locales y un diccionario para agrupar los datos solicitados por teclado (`registrar_mascota` y `mostrar_informacion_mascota`), sin utilizar clases ni objetos.

2. **Programación Orientada a Objetos (`programacion_poo/`):**  
   Separa la definición del modelo y la ejecución en dos módulos:
   - `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
   - `main.py`: importa la clase `Mascota`, crea múltiples objetos (`mascota_1`, `mascota_2`, `mascota_3`) y ejecuta sus métodos.

---

## Estructura del proyecto

```text
Semana 3/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

---

## Cómo ejecutar los programas

Desde la carpeta `Parcial 1/Semana 3`:

```bash
# Programa 1: Programación Tradicional (solicita datos por teclado)
python programacion_tradicional/tradicional.py

# Programa 2: Programación Orientada a Objetos
python programacion_poo/main.py
```

---

## Reflexión sobre las diferencias encontradas

- **Organización del código y modularidad:** En la programación tradicional, el problema se divide en funciones que reciben datos externos como parámetros (por ejemplo, un diccionario). En POO, los datos y las acciones que operan sobre ellos se agrupan dentro de una misma unidad lógica (`Mascota`), lo que permite separar fácilmente la definición de la entidad (`mascota.py`) de su uso (`main.py`).
- **Gestión de la información y abstracción:** En el enfoque tradicional, quien llama a las funciones debe conocer la estructura interna del diccionario (`mascota["nombre"]`, `mascota["edad"]`). En POO, la clase `Mascota` abstrae la entidad real: cada objeto mantiene su propio estado en sus atributos (`self.nombre`, `self.especie`, `self.edad`) y expone métodos claros como `mostrar_informacion()` o `hacer_sonido()`.
- **Escalabilidad y mantenimiento:** Para programas pequeños y lineales, la programación tradicional es directa y rápida de escribir. Sin embargo, conforme el sistema crece (por ejemplo, agregando más tipos de mascotas, comportamientos específicos o validaciones), la POO facilita reutilizar código, crear múltiples instancias independientes y extender funcionalidades sin modificar el resto del programa.
