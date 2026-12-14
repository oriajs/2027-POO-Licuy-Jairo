"""
Programa 1: Sistema básico de gestión de mascotas (Programación Tradicional).
Enfoque procedimental: utiliza únicamente variables y funciones, sin clases ni objetos.
"""


def solicitar_texto(mensaje: str) -> str:
    """Solicita un texto no vacío por teclado."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: este campo no puede estar vacío. Intente nuevamente.")


def solicitar_edad() -> int:
    """Solicita la edad de la mascota como un número entero no negativo."""
    while True:
        entrada = input("Ingrese la edad de la mascota (en años): ").strip()
        try:
            edad = int(entrada)
            if edad >= 0:
                return edad
            print("Error: la edad no puede ser negativa.")
        except ValueError:
            print("Error: debe ingresar un número entero válido para la edad.")


def registrar_mascota():
    """
    Solicita por teclado los datos básicos de la mascota
    y los devuelve almacenados en variables simples.
    """
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = solicitar_texto("Ingrese el nombre de la mascota: ")
    especie = solicitar_texto("Ingrese la especie de la mascota (ej. Perro, Gato): ")
    edad = solicitar_edad()
    return nombre, especie, edad


def mostrar_informacion(nombre: str, especie: str, edad: int) -> None:
    """Muestra en consola la información registrada de la mascota de forma organizada."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} año(s)")
    print("---------------------------------")


def main() -> None:
    """Función principal que coordina el registro y la visualización de la mascota."""
    # Almacenamiento de datos en variables independientes
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()

    # Llamada a la función encargada de mostrar los datos
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)


if __name__ == "__main__":
    main()
