"""
Módulo mascota.py
Define la clase Mascota aplicando los principios de la Programación
Orientada a Objetos: abstracción, atributos y métodos.
"""


class Mascota:
    """
    Representa una mascota dentro del sistema de gestión.
    Abstrae sus características esenciales (nombre, especie, edad)
    y su comportamiento (mostrar información y emitir un sonido).
    """

    # Diccionario de sonidos típicos según la especie
    _SONIDOS_POR_ESPECIE = {
        "perro": "¡Guau, guau!",
        "gato": "¡Miau!",
        "ave": "¡Pío, pío!",
        "pájaro": "¡Pío, pío!",
        "vaca": "¡Muuu!",
        "pato": "¡Cuac, cuac!",
    }

    def __init__(self, nombre, especie, edad):
        """
        Constructor de la clase Mascota.
        Inicializa los atributos de cada objeto creado.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra en pantalla los datos básicos de la mascota."""
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")

    def hacer_sonido(self):
        """Emite el sonido característico según la especie de la mascota."""
        sonido = self._SONIDOS_POR_ESPECIE.get(
            self.especie.strip().lower(),
            "*hace un sonido característico*",
        )
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
