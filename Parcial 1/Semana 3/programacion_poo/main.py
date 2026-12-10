"""
Programa 2: Sistema de gestión de mascotas (Programación Orientada a Objetos)
Archivo principal que instancia objetos de la clase Mascota y ejecuta sus métodos.
"""

from mascota import Mascota


def main():
    """Función principal que crea objetos Mascota y prueba sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación (instanciación) de al menos dos objetos de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 4)
    mascota_2 = Mascota("Luna", "Gato", 2)
    mascota_3 = Mascota("Kiwi", "Ave", 1)

    # Lista de objetos para recorrerlos y ejecutar sus métodos de forma uniforme
    mascotas = [mascota_1, mascota_2, mascota_3]

    for indice, mascota in enumerate(mascotas, start=1):
        print(f"--- Mascota {indice} ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print("-" * 33)


if __name__ == "__main__":
    main()
