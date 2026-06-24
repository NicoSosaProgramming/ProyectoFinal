"""
Módulo: interfaz.py
--------------------
Contiene todo lo relacionado a la presentación visual del programa:
el menú principal, los mensajes de éxito/error/información (con color
usando colorama) y el formato en que se muestran los productos en
la terminal.

Mantener la parte visual separada de la lógica de negocio permite,
por ejemplo, cambiar el diseño del menú sin tocar la lógica de la
base de datos.
"""

from colorama import init, Fore, Style

# Inicializa colorama. autoreset=True hace que el color se reinicie
# automáticamente después de cada print, sin tener que agregar
# Style.RESET_ALL manualmente en cada mensaje.
init(autoreset=True)


def mostrar_menu_principal():
    """Imprime el menú principal con todas las opciones disponibles."""
    print(Fore.CYAN + Style.BRIGHT + "\n===== SISTEMA DE GESTIÓN DE INVENTARIO =====")
    print(Fore.CYAN + "1." + Style.RESET_ALL + " Registrar nuevo producto")
    print(Fore.CYAN + "2." + Style.RESET_ALL + " Visualizar productos")
    print(Fore.CYAN + "3." + Style.RESET_ALL + " Buscar producto")
    print(Fore.CYAN + "4." + Style.RESET_ALL + " Actualizar producto")
    print(Fore.CYAN + "5." + Style.RESET_ALL + " Eliminar producto")
    print(Fore.CYAN + "6." + Style.RESET_ALL + " Reporte de stock bajo")
    print(Fore.CYAN + "7." + Style.RESET_ALL + " Salir")
    print(Fore.CYAN + Style.BRIGHT + "=============================================")


def mostrar_submenu_busqueda():
    """Imprime las opciones disponibles para buscar un producto."""
    print(Fore.YELLOW + "\n--- Buscar producto ---")
    print("1. Por ID")
    print("2. Por nombre")
    print("3. Por categoría")


def mostrar_exito(mensaje):
    """Imprime un mensaje de éxito en color verde."""
    print(Fore.GREEN + f"\n✔ {mensaje}")


def mostrar_error(mensaje):
    """Imprime un mensaje de error en color rojo."""
    print(Fore.RED + f"\n✘ {mensaje}")


def mostrar_info(mensaje):
    """Imprime un mensaje informativo en color azul."""
    print(Fore.BLUE + f"\nℹ {mensaje}")


def mostrar_advertencia(mensaje):
    """Imprime un mensaje de advertencia en color amarillo."""
    print(Fore.YELLOW + f"\n⚠ {mensaje}")


def mostrar_encabezado_tabla():
    """Imprime el encabezado de la tabla usada para listar productos."""
    print(Fore.MAGENTA + Style.BRIGHT +
          f"\n{'ID':<5}{'Nombre':<20}{'Categoría':<15}{'Cantidad':<10}{'Precio':<10}{'Descripción':<30}")
    print(Fore.MAGENTA + "-" * 90)


def mostrar_fila_producto(producto):
    """
    Imprime una fila de la tabla con los datos de un producto.
    'producto' es una fila de sqlite3 (sqlite3.Row), por lo que se
    puede acceder a sus columnas por nombre.
    """
    descripcion = producto["descripcion"] if producto["descripcion"] else "-"
    categoria = producto["categoria"] if producto["categoria"] else "-"
    print(f"{producto['id']:<5}"
          f"{producto['nombre']:<20}"
          f"{categoria:<15}"
          f"{producto['cantidad']:<10}"
          f"${producto['precio']:<9.2f}"
          f"{descripcion:<30}")


def mostrar_lista_productos(productos):
    """
    Muestra una lista completa de productos en formato de tabla.
    Si la lista está vacía, informa que no hay productos.
    """
    if not productos:
        mostrar_info("No hay productos para mostrar.")
        return

    mostrar_encabezado_tabla()
    for producto in productos:
        mostrar_fila_producto(producto)


def mostrar_detalle_producto(producto):
    """Muestra los datos de un único producto en formato detallado."""
    print(Fore.CYAN + f"\nID:          {producto['id']}")
    print(f"Nombre:      {producto['nombre']}")
    print(f"Categoría:   {producto['categoria'] if producto['categoria'] else '-'}")
    print(f"Cantidad:    {producto['cantidad']}")
    print(f"Precio:      ${producto['precio']:.2f}")
    print(f"Descripción: {producto['descripcion'] if producto['descripcion'] else '-'}")


def pausar():
    """Pausa la ejecución hasta que el usuario presione Enter."""
    input(Fore.WHITE + "\nPresione Enter para continuar...")
