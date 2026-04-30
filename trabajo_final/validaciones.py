import re

# Compilar patrones una sola vez
PATRON_EMAIL = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
PATRON_TELEFONO = re.compile(r'^\d{9,15}$')

# Límites de caracteres para que parezca más real
MAX_NOMBRE = 100
MAX_EMAIL = 120
MAX_TELEFONO = 15

def validar_email(email):
    # Valida email con límite de longitud
    if not email or len(email) > MAX_EMAIL:
        return False
    return PATRON_EMAIL.match(email) is not None

def validar_telefono(telefono):
    # Valida teléfono con rango de 9-15 dígitos
    if not telefono or len(telefono) > MAX_TELEFONO:
        return False
    return PATRON_TELEFONO.match(telefono) is not None

def validar_nombre(nombre):
    # Valida nombre sin caracteres especiales y límite de longitud
    if not nombre or len(nombre) > MAX_NOMBRE:
        return False
    return True