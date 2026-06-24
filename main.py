"""
Módulo: main.py
-----------------
Punto de entrada del programa. Se encarga de:
1. Inicializar la base de datos (crear la tabla si no existe).
2. Mostrar el menú principal en un bucle.
3. Llamar a la función correspondiente de 'operaciones.py' según
   la opción elegida por el usuario.

Ejecutar este archivo con: python main.py
"""

import database
import interfaz
import operaciones


def main():
    """Función principal: inicializa la base de datos y ejecuta el menú."""
    database.crear_tabla()

    while True:
        interfaz.mostrar_menu_principal()
        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            operaciones.registrar_producto()

        elif opcion == "2":
            operaciones.visualizar_productos()

        elif opcion == "3":
            operaciones.buscar_producto()

        elif opcion == "4":
            operaciones.actualizar_producto()

        elif opcion == "5":
            operaciones.eliminar_producto()

        elif opcion == "6":
            operaciones.reporte_stock_bajo()

        elif opcion == "7":
            interfaz.mostrar_info("Gracias por usar el sistema. ¡Hasta luego!")
            break

        else:
            interfaz.mostrar_error("Opción no válida, intente de nuevo.")

        interfaz.pausar()


if __name__ == "__main__":
    main()
