"""
Tarea Semana 2 - Programación Orientada a Objetos (POO)
Representación de un objeto del mundo real (Automóvil) mediante una clase en Python.
"""


class Automovil:
    """Clase que modela un automóvil con sus atributos y comportamientos básicos."""

    def __init__(self, marca: str, modelo: str, anio: int, color: str) -> None:
        """Inicializa un nuevo objeto Automovil con sus datos básicos."""
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.encendido = False
        self.velocidad_actual = 0

    def encender(self) -> None:
        """Enciende el motor del automóvil si se encuentra apagado."""
        if not self.encendido:
            self.encendido = True
            print(f"[{self.marca} {self.modelo}] El automóvil ha sido encendido.")
        else:
            print(f"[{self.marca} {self.modelo}] El automóvil ya estaba encendido.")

    def acelerar(self, incremento: int) -> None:
        """Aumenta la velocidad actual si el automóvil está encendido y el incremento es válido."""
        if not self.encendido:
            print(
                f"[{self.marca} {self.modelo}] No se puede acelerar porque el motor está apagado."
            )
            return

        if incremento <= 0:
            print(
                f"[{self.marca} {self.modelo}] El incremento de velocidad debe ser mayor que 0."
            )
            return

        self.velocidad_actual += incremento
        print(
            f"[{self.marca} {self.modelo}] Acelerando... Velocidad actual: {self.velocidad_actual} km/h."
        )

    def frenar(self, decremento: int) -> None:
        """Reduce la velocidad actual sin permitir valores negativos."""
        if decremento <= 0:
            print(
                f"[{self.marca} {self.modelo}] El decremento de velocidad debe ser mayor que 0."
            )
            return

        if self.velocidad_actual == 0:
            print(f"[{self.marca} {self.modelo}] El automóvil ya está detenido.")
            return

        self.velocidad_actual = max(0, self.velocidad_actual - decremento)
        print(
            f"[{self.marca} {self.modelo}] Frenando... Velocidad actual: {self.velocidad_actual} km/h."
        )

    def apagar(self) -> None:
        """Apaga el motor del automóvil siempre que esté detenido."""
        if not self.encendido:
            print(f"[{self.marca} {self.modelo}] El automóvil ya está apagado.")
            return

        if self.velocidad_actual > 0:
            print(
                f"[{self.marca} {self.modelo}] Detenga el automóvil antes de apagar el motor."
            )
            return

        self.encendido = False
        print(f"[{self.marca} {self.modelo}] El automóvil ha sido apagado.")

    def mostrar_estado(self) -> None:
        """Muestra la información general y el estado actual del automóvil."""
        estado_motor = "Encendido" if self.encendido else "Apagado"
        print("----------------------------------------")
        print(f"Marca:     {self.marca}")
        print(f"Modelo:    {self.modelo}")
        print(f"Año:       {self.anio}")
        print(f"Color:     {self.color}")
        print(f"Motor:     {estado_motor}")
        print(f"Velocidad: {self.velocidad_actual} km/h")
        print("----------------------------------------")


def main() -> None:
    """Función principal que crea y utiliza dos objetos de la clase Automovil."""
    # Creación de al menos dos objetos diferentes a partir de la clase Automovil
    auto_1 = Automovil("Toyota", "Corolla", 2024, "Blanco")
    auto_2 = Automovil("Chevrolet", "Spark", 2022, "Rojo")

    print("=== Estado inicial de los automóviles ===")
    auto_1.mostrar_estado()
    auto_2.mostrar_estado()

    print("\n=== Uso del primer automóvil (Toyota Corolla) ===")
    auto_1.acelerar(20)  # Intento de acelerar apagado
    auto_1.encender()
    auto_1.acelerar(40)
    auto_1.acelerar(25)
    auto_1.frenar(30)
    auto_1.mostrar_estado()

    print("\n=== Uso del segundo automóvil (Chevrolet Spark) ===")
    auto_2.encender()
    auto_2.acelerar(50)
    auto_2.frenar(50)
    auto_2.apagar()
    auto_2.mostrar_estado()


if __name__ == "__main__":
    main()
