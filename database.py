"""
Módulo: database.py
--------------------
Responsable de toda la interacción con la base de datos SQLite.
Contiene la conexión, la creación de la tabla y las funciones CRUD
(Crear, Leer, Actualizar, Eliminar) sobre la tabla 'productos'.

Mantener todo el SQL aislado en este módulo permite que el resto de
la aplicación no necesite saber cómo se guardan los datos, solo qué
operaciones puede pedir (registrar, listar, actualizar, eliminar, etc.).
"""

import sqlite3

NOMBRE_BD = "inventario.db"


def conectar():
    """
    Crea y retorna una conexión a la base de datos.
    Se usa en cada función para abrir la conexión justo antes de
    operar y cerrarla después, evitando dejar conexiones abiertas.
    """
    conexion = sqlite3.connect(NOMBRE_BD)
    # Permite acceder a las columnas por nombre (fila["nombre"]) además de por índice.
    conexion.row_factory = sqlite3.Row
    return conexion


def crear_tabla():
    """
    Crea la tabla 'productos' si todavía no existe.
    Se debe llamar una vez al iniciar la aplicación.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)
    conexion.commit()
    conexion.close()


def insertar_producto(nombre, descripcion, cantidad, precio, categoria):
    """
    Inserta un nuevo producto en la base de datos.
    Retorna el id generado para el nuevo producto.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria))
    conexion.commit()
    nuevo_id = cursor.lastrowid
    conexion.close()
    return nuevo_id


def obtener_todos_los_productos():
    """
    Retorna una lista con todos los productos registrados,
    ordenados por id.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos ORDER BY id")
    filas = cursor.fetchall()
    conexion.close()
    return filas


def obtener_producto_por_id(id_producto):
    """
    Busca y retorna un único producto según su id.
    Retorna None si no existe ningún producto con ese id.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos WHERE id = ?", (id_producto,))
    fila = cursor.fetchone()
    conexion.close()
    return fila


def buscar_productos_por_nombre(texto_busqueda):
    """
    Busca productos cuyo nombre contenga el texto indicado
    (búsqueda parcial, sin importar mayúsculas/minúsculas).
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT * FROM productos
        WHERE nombre LIKE ?
        ORDER BY id
    """, (f"%{texto_busqueda}%",))
    filas = cursor.fetchall()
    conexion.close()
    return filas


def buscar_productos_por_categoria(texto_busqueda):
    """
    Busca productos cuya categoría contenga el texto indicado
    (búsqueda parcial, sin importar mayúsculas/minúsculas).
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT * FROM productos
        WHERE categoria LIKE ?
        ORDER BY id
    """, (f"%{texto_busqueda}%",))
    filas = cursor.fetchall()
    conexion.close()
    return filas


def actualizar_producto(id_producto, nombre, descripcion, cantidad, precio, categoria):
    """
    Actualiza los datos de un producto existente identificado por su id.
    Retorna True si se modificó alguna fila, False si el id no existía.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """, (nombre, descripcion, cantidad, precio, categoria, id_producto))
    conexion.commit()
    filas_afectadas = cursor.rowcount
    conexion.close()
    return filas_afectadas > 0


def eliminar_producto(id_producto):
    """
    Elimina un producto de la base de datos según su id.
    Retorna True si se eliminó algún registro, False si el id no existía.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
    conexion.commit()
    filas_afectadas = cursor.rowcount
    conexion.close()
    return filas_afectadas > 0


def obtener_productos_con_stock_bajo(limite):
    """
    Retorna los productos cuya cantidad sea menor o igual al límite indicado.
    Útil para el reporte de stock bajo.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT * FROM productos
        WHERE cantidad <= ?
        ORDER BY cantidad ASC
    """, (limite,))
    filas = cursor.fetchall()
    conexion.close()
    return filas
