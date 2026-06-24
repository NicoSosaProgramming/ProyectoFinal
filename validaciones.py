"""
Módulo: validaciones.py
------------------------
Contiene funciones para solicitar datos al usuario por terminal,
validando que el formato sea correcto antes de continuar.

Centralizar las validaciones acá evita repetir código y asegura
que, por ejemplo, "cantidad" siempre se valide de la misma forma
en toda la aplicación.
"""

from interfaz import mostrar_error


def pedir_texto_no_vacio(mensaje):
    """
    Solicita un texto al usuario y repite la pregunta hasta que
    ingrese algo distinto de una cadena vacía.
    """
    while True:
        valor = input(mensaje).strip()
        if valor != "":
            return valor
        mostrar_error("Este campo no puede estar vacío.")


def pedir_texto_opcional(mensaje):
    """
    Solicita un texto al usuario que puede quedar vacío
    (por ejemplo, la descripción o la categoría).
    """
    return input(mensaje).strip()


def pedir_entero_positivo(mensaje):
    """
    Solicita un número entero mayor o igual a 0.
    Repite la pregunta hasta recibir un valor válido.
    """
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return int(valor)
        mostrar_error("Debe ingresar un número entero válido (ej: 0, 1, 25).")


def pedir_precio_valido(mensaje):
    """
    Solicita un número real (decimal) mayor o igual a 0, para usarlo
    como precio. Acepta tanto coma como punto como separador decimal.
    """
    while True:
        valor = input(mensaje).strip().replace(",", ".")
        try:
            precio = float(valor)
            if precio < 0:
                mostrar_error("El precio no puede ser negativo.")
                continue
            return precio
        except ValueError:
            mostrar_error("Debe ingresar un número válido (ej: 199.99).")


def pedir_id_valido(mensaje):
    """
    Solicita un número entero positivo para usarlo como ID de producto.
    Retorna None si el usuario ingresa un valor no numérico,
    para permitir cancelar la operación.
    """
    valor = input(mensaje).strip()
    if valor.isdigit():
        return int(valor)
    return None
