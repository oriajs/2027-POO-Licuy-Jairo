"""
Módulo mascota.py: Define la clase Mascota aplicando los principios de
Programación Orientada a Objetos (abstracción, atributos y métodos).
"""


class Mascota:
    """
    Representa una mascota mediante abstracción, modelando sus características
    esenciales (nombre, especie, edad) y su comportamiento (mostrar información
    y emitir sonido).
    """

    # Diccionario de sonidos típicos por especie para mantener un comportamiento uniforme
    SONIDOS_POR_ESPECIE = {
        "perro": "¡Guau, guau!",
        "gato": "¡Miau!",
        "pajaro": "¡Pío, pío!",
        "pájaro": "¡Pío, pío!",
        "ave": "¡Pío, pío!",
        "vaca": "¡Muuu!",
        "pato": "¡Cuac, cuac!",
    }

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        """
        Constructor de la clase Mascota. Inicializa los atributos de cada objeto.

        :param nombre: Nombre de la mascota.
        :param especie: Especie a la que pertenece (ej. Perro, Gato).
        :param edad: Edad de la mascota en años.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra en consola los atributos de la mascota de forma organizada."""
        print("--- Información de la Mascota ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")
        print("---------------------------------")

    def hacer_sonido(self) -> None:
        """Emite un sonido acorde a la especie de la mascota."""
        especie_normalizada = self.especie.strip().lower()
        sonido = self.SONIDOS_POR_ESPECIE.get(
            especie_normalizada,
            f"emite un sonido característico de {self.especie}.",
        )
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
