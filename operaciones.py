"""
Módulo: operaciones.py
------------------------
Contiene la lógica de negocio de la aplicación. Cada función
corresponde a una opción del menú principal: pide los datos
necesarios (usando validaciones.py), llama a la base de datos
(database.py) y muestra el resultado (usando interfaz.py).

Este módulo actúa como "intermediario" entre la interfaz, las
validaciones y la base de datos.
"""

import database
import interfaz
import validaciones


def registrar_producto():
    """Pide los datos de un nuevo producto y lo guarda en la base de datos."""
    interfaz.mostrar_info("Registro de nuevo producto. Complete los siguientes datos:")

    nombre = validaciones.pedir_texto_no_vacio("Nombre del producto: ").capitalize()
    descripcion = validaciones.pedir_texto_opcional("Descripción (opcional): ")
    categoria = validaciones.pedir_texto_opcional("Categoría (opcional): ").capitalize()
    cantidad = validaciones.pedir_entero_positivo("Cantidad disponible: ")
    precio = validaciones.pedir_precio_valido("Precio: ")

    nuevo_id = database.insertar_producto(nombre, descripcion, cantidad, precio, categoria)
    interfaz.mostrar_exito(f"Producto '{nombre}' registrado con éxito (ID: {nuevo_id}).")


def visualizar_productos():
    """Muestra todos los productos registrados en la base de datos."""
    productos = database.obtener_todos_los_productos()
    interfaz.mostrar_info("Lista de productos registrados:")
    interfaz.mostrar_lista_productos(productos)


def buscar_producto():
    """
    Permite buscar un producto por ID, por nombre o por categoría,
    según lo que elija el usuario.
    """
    interfaz.mostrar_submenu_busqueda()
    opcion = input("\nSeleccione una opción de búsqueda: ").strip()

    if opcion == "1":
        id_producto = validaciones.pedir_id_valido("Ingrese el ID del producto: ")
        if id_producto is None:
            interfaz.mostrar_error("Debe ingresar un ID numérico válido.")
            return
        producto = database.obtener_producto_por_id(id_producto)
        if producto:
            interfaz.mostrar_detalle_producto(producto)
        else:
            interfaz.mostrar_error(f"No se encontró ningún producto con ID {id_producto}.")

    elif opcion == "2":
        texto = validaciones.pedir_texto_no_vacio("Ingrese el nombre a buscar: ")
        resultados = database.buscar_productos_por_nombre(texto)
        interfaz.mostrar_lista_productos(resultados)

    elif opcion == "3":
        texto = validaciones.pedir_texto_no_vacio("Ingrese la categoría a buscar: ")
        resultados = database.buscar_productos_por_categoria(texto)
        interfaz.mostrar_lista_productos(resultados)

    else:
        interfaz.mostrar_error("Opción de búsqueda no válida.")


def actualizar_producto():
    """
    Permite actualizar los datos de un producto existente, identificado
    por su ID. Si el usuario deja un campo vacío, se conserva el valor actual.
    """
    id_producto = validaciones.pedir_id_valido("Ingrese el ID del producto a actualizar: ")
    if id_producto is None:
        interfaz.mostrar_error("Debe ingresar un ID numérico válido.")
        return

    producto_actual = database.obtener_producto_por_id(id_producto)
    if not producto_actual:
        interfaz.mostrar_error(f"No se encontró ningún producto con ID {id_producto}.")
        return

    interfaz.mostrar_info("Datos actuales del producto:")
    interfaz.mostrar_detalle_producto(producto_actual)
    interfaz.mostrar_info("Ingrese los nuevos datos. Deje vacío el campo para mantener el valor actual.")

    nombre_input = validaciones.pedir_texto_opcional(f"Nombre [{producto_actual['nombre']}]: ")
    nombre = nombre_input.capitalize() if nombre_input != "" else producto_actual["nombre"]

    descripcion_input = validaciones.pedir_texto_opcional(f"Descripción [{producto_actual['descripcion'] or '-'}]: ")
    descripcion = descripcion_input if descripcion_input != "" else producto_actual["descripcion"]

    categoria_input = validaciones.pedir_texto_opcional(f"Categoría [{producto_actual['categoria'] or '-'}]: ")
    categoria = categoria_input.capitalize() if categoria_input != "" else producto_actual["categoria"]

    cantidad_input = input(f"Cantidad [{producto_actual['cantidad']}]: ").strip()
    if cantidad_input == "":
        cantidad = producto_actual["cantidad"]
    elif cantidad_input.isdigit():
        cantidad = int(cantidad_input)
    else:
        interfaz.mostrar_error("Cantidad inválida. Se mantendrá el valor actual.")
        cantidad = producto_actual["cantidad"]

    precio_input = input(f"Precio [{producto_actual['precio']:.2f}]: ").strip().replace(",", ".")
    if precio_input == "":
        precio = producto_actual["precio"]
    else:
        try:
            precio = float(precio_input)
        except ValueError:
            interfaz.mostrar_error("Precio inválido. Se mantendrá el valor actual.")
            precio = producto_actual["precio"]

    actualizado = database.actualizar_producto(id_producto, nombre, descripcion, cantidad, precio, categoria)
    if actualizado:
        interfaz.mostrar_exito(f"Producto con ID {id_producto} actualizado correctamente.")
    else:
        interfaz.mostrar_error("No se pudo actualizar el producto.")


def eliminar_producto():
    """Elimina un producto de la base de datos según el ID indicado."""
    id_producto = validaciones.pedir_id_valido("Ingrese el ID del producto a eliminar: ")
    if id_producto is None:
        interfaz.mostrar_error("Debe ingresar un ID numérico válido.")
        return

    producto = database.obtener_producto_por_id(id_producto)
    if not producto:
        interfaz.mostrar_error(f"No se encontró ningún producto con ID {id_producto}.")
        return

    interfaz.mostrar_detalle_producto(producto)
    confirmacion = input("\n¿Confirma que desea eliminar este producto? (s/n): ").strip().lower()

    if confirmacion == "s":
        database.eliminar_producto(id_producto)
        interfaz.mostrar_exito(f"Producto con ID {id_producto} eliminado correctamente.")
    else:
        interfaz.mostrar_info("Operación cancelada. El producto no fue eliminado.")


def reporte_stock_bajo():
    """
    Pide un límite de cantidad y muestra todos los productos cuyo
    stock sea igual o menor a ese límite.
    """
    limite = validaciones.pedir_entero_positivo("Ingrese el límite de cantidad para el reporte: ")
    productos = database.obtener_productos_con_stock_bajo(limite)

    interfaz.mostrar_info(f"Productos con cantidad igual o menor a {limite}:")
    interfaz.mostrar_lista_productos(productos)
