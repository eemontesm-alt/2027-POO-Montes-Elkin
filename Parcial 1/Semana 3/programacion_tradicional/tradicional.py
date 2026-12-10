"""
Programa 1: Sistema de gestión de mascotas (Programación Tradicional)
Resuelve el registro y visualización de mascotas utilizando únicamente
variables, estructuras básicas y funciones (sin clases ni objetos).
"""


def solicitar_texto(mensaje):
    """Solicita una cadena de texto no vacía por teclado."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: este campo no puede estar vacío. Intente nuevamente.")


def solicitar_edad(mensaje):
    """Solicita una edad entera válida (mayor o igual a 0) por teclado."""
    while True:
        entrada = input(mensaje).strip()
        try:
            edad = int(entrada)
            if edad >= 0:
                return edad
            print("Error: la edad no puede ser negativa.")
        except ValueError:
            print("Error: ingrese un número entero válido para la edad.")


def registrar_mascota():
    """
    Solicita los datos básicos de una mascota mediante teclado
    y los devuelve en una estructura simple (diccionario).
    """
    print("\n--- Registro de Mascota ---")
    nombre = solicitar_texto("Ingrese el nombre de la mascota: ")
    especie = solicitar_texto("Ingrese la especie (ej. Perro, Gato, Ave): ")
    edad = solicitar_edad("Ingrese la edad (en años): ")

    # Almacenamiento de datos sin usar clases ni objetos
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }
    return mascota


def mostrar_informacion_mascota(mascota):
    """Muestra de forma organizada la información registrada de la mascota."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} año(s)")
    print("-" * 33)


def main():
    """Función principal que coordina el flujo del programa tradicional."""
    print("=== Sistema de Gestión de Mascotas (Programación Tradicional) ===")

    # Uso de funciones para registrar y mostrar los datos
    mascota_registrada = registrar_mascota()
    mostrar_informacion_mascota(mascota_registrada)


if __name__ == "__main__":
    main()
