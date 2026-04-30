from crud import (
    leer_agenda,
    agregar_contacto,
    eliminar_contacto,
    buscar_contacto,
    modificar_contacto,
    mostrar_contactos
)


def menu():
    # Menú principal de la agenda
    agenda = leer_agenda()
    while True:
        print("\n=== AGENDA DE CONTACTOS ===")
        print("1. Agregar contacto")
        print("2. Eliminar contacto")
        print("3. Buscar contacto")
        print("4. Modificar contacto")
        print("5. Mostrar todos los contactos")
        print("6. Salir")
        opcion = select_option()

        match opcion:
            case 1:
                agregar_contacto(agenda)
            case 2:
                eliminar_contacto(agenda)
            case 3:
                nombre = input("Ingrese el nombre del contacto a buscar: ").capitalize()
                buscar_contacto(nombre, agenda=agenda)
            case 4:
                modificar_contacto(agenda)
            case 5:
                mostrar_contactos(agenda)
            case 6:
                print("Saliendo del programa.")
                break


def select_option():
    # Valida y devuelve la opción seleccionada por el usuario
    while True:
        print("Seleccione una opción (1-6):")
        opcion = input("> ").strip()

        # Validar que sea un número
        if not opcion.isdigit():
            print("Debe introducir un número.")
            continue

        opcion = int(opcion)

        # Validar rango permitido
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("La opción debe estar entre 1 y 6.")


if __name__ == "__main__":
    menu()
