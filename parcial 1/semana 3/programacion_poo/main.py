"""
Archivo principal (main.py) del sistema de gestión de mascotas con enfoque POO.
Importa la clase Mascota, instancia objetos y ejecuta sus métodos.
"""

from mascota import Mascota


def main() -> None:
    """Crea objetos de tipo Mascota y ejecuta sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación (instanciación) de al menos dos objetos de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 3)
    mascota_2 = Mascota("Luna", "Gato", 2)
    mascota_3 = Mascota("Kiwi", "Ave", 1)

    # Agrupación de los objetos para recorrerlos y ejecutar sus métodos
    mascotas = [mascota_1, mascota_2, mascota_3]

    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print()


if __name__ == "__main__":
    main()
