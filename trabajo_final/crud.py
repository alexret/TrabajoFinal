from validaciones import validar_email, validar_telefono, validar_nombre, MAX_NOMBRE, MAX_EMAIL, MAX_TELEFONO
import json
import os

ARCHIVO_AGENDA = "contactos.json"


def guardar_agenda(agenda):
    # Guarda la agenda en archivo JSON
    try:
        with open(ARCHIVO_AGENDA, "w") as f:
            json.dump(agenda, f, indent=4)
    except IOError as e:
        print(f"Error al guardar la agenda: {e}")


def leer_agenda():
    # Lee la agenda desde el archivo JSON
    # Si el archivo NO existe, lo creamos vacío
    if not os.path.exists(ARCHIVO_AGENDA):
        print("Archivo no encontrado. Creando uno nuevo...")
        with open(ARCHIVO_AGENDA, "w") as f:
            json.dump({}, f, indent=4)
        return {}

    # Si existe, lo cargamos
    try:
        with open(ARCHIVO_AGENDA, "r") as f:
            contactos = json.load(f)
            return contactos
    except json.JSONDecodeError:
        # Si el archivo está corrupto, lo reiniciamos
        print("El archivo estaba dañado. Se ha reiniciado.")
        with open(ARCHIVO_AGENDA, "w") as f2:
            json.dump({}, f2, indent=4)
        return {}
    except (IOError, PermissionError) as e:
        print(f"Error al leer la agenda: {e}")
        return {}


def agregar_contacto(agenda):
    # Agrega un nuevo contacto a la agenda
    nombre = input(f"Ingrese el nombre del contacto (máx {MAX_NOMBRE} caracteres): ").capitalize().strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return
    if not validar_nombre(nombre):
        print(f"El nombre no puede exceder {MAX_NOMBRE} caracteres.")
        return
    
    if nombre in agenda:
        print("El contacto ya existe en la agenda.")
        return
    
    email = input(f"Ingrese el email del contacto (máx {MAX_EMAIL} caracteres): ").strip()
    if not email:
        print("El email no puede estar vacío.")
        return
    if not validar_email(email):
        print(f"Email inválido o mayor a {MAX_EMAIL} caracteres. Intente de nuevo.")
        return
    
    telefono = input(f"Ingrese el teléfono del contacto (9-{MAX_TELEFONO} dígitos): ").strip()
    if not telefono:
        print("El teléfono no puede estar vacío.")
        return
    if not validar_telefono(telefono):
        print(f"Teléfono inválido. Debe tener entre 9 y {MAX_TELEFONO} dígitos.")
        return
    
    agenda[nombre] = { "email": email, "telefono": telefono }
    guardar_agenda(agenda)
    print(f"Contacto '{nombre}' agregado correctamente.")


def eliminar_contacto(agenda):
    # Elimina un contacto de la agenda
    nombre = input("Ingrese el nombre del contacto a eliminar: ").capitalize()

    if nombre in agenda:
        del agenda[nombre]
        print(f"Contacto '{nombre}' eliminado correctamente.")
        guardar_agenda(agenda)
    else:
        print("El contacto no existe.")


def buscar_contacto(nombre, agenda):
    # Busca un contacto en la agenda
    nombre = nombre.capitalize().strip()
    if nombre in agenda:
        print(f"Contacto encontrado: {nombre}, Email: {agenda[nombre]['email']}, Teléfono: {agenda[nombre]['telefono']}")
        return agenda[nombre]
    else:
        return None


def modificar_contacto(agenda):
    # Modifica los datos de un contacto existente
    nombre = input("Ingrese el nombre del contacto a modificar: ").capitalize()

    contacto = buscar_contacto(nombre, agenda)
    
    if contacto is None:
        print("El contacto no existe.")
        return
    
    nuevo_email = input("Ingrese el nuevo email (deje vacío para no cambiar): ")
    if nuevo_email and not validar_email(nuevo_email):
        print("Email inválido. Intente de nuevo.")
        return

    nuevo_telefono = input("Ingrese el nuevo teléfono (deje vacío para no cambiar): ")
    if nuevo_telefono and not validar_telefono(nuevo_telefono):
        print("Teléfono inválido. Intente de nuevo.")
        return

    if contacto:
        if nuevo_email:
            contacto["email"] = nuevo_email
        if nuevo_telefono:
            contacto["telefono"] = nuevo_telefono

        guardar_agenda(agenda)
        print("Contacto modificado correctamente.")
    else:
        print("El contacto no existe.")


def mostrar_contactos(agenda):
    # Muestra todos los contactos de la agenda
    if not agenda:
        print("La agenda está vacía.")
        return

    print("Contactos en la agenda:")
    for nombre, info in agenda.items():
        print(f"{nombre}: Email: {info['email']}, Teléfono: {info['telefono']}")
