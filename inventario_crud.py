from database import connect_db

import sqlite3

connection = connect_db("inventario.db")

# create_table(connection);

def insert_products(producto):
    cursor = connection.cursor()

    try:
        cursor.execute("BEGIN TRANSACTION")
        cursor.execute('''
                INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
                VALUES (?,?,?,?,?) 
                ''', producto)
        connection.commit()
        return True 
    except sqlite3.Error as e:
        connection.rollback()
        print(f"Error al registrar producto. Error: {e}")
        return False # RETORNA FALSE SI HUBO UN ERROR

# datos_producto = ("Harina de trigo", "Tipo 00", "300", "1900", "Harinas")

# insert_products(datos_producto)

def show_all_products():
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM productos")
        all_products = cursor.fetchall()
        
        return all_products

    except sqlite3.Error as e:
        print(f"Error al consultar base de datos. Detalles del error: {e}")


# show_all_products()

def search_product(product_data, type):
    cursor = connection.cursor()
    try: 
        if type == "nombre":
            cursor.execute("Select * FROM productos WHERE nombre = ?", (product_data,))
        
        if type == "categoria":
            cursor.execute("Select * FROM productos WHERE categoria = ?", (product_data,))
        
        if type == "numero":
            product_id = int(product_data)
            cursor.execute("Select * FROM productos WHERE id = ?", (product_id,))

        fetch_products = cursor.fetchall() 

        return fetch_products   

    except sqlite3.Error as e:
        print(f"Error al generar la consulta. Detalle del error: {e}")

# producto_buscado = ("Harina de trigo")

# show_product(producto_buscado)

def update_product_name(product_id, new_data, data_type):
    cursor = connection.cursor()

    try:
        cursor.execute("BEGIN TRANSACTION")

        if data_type == "1":
            nombre = new_data.capitalize().strip()
            cursor.execute("UPDATE productos SET nombre = ? WHERE id = ?", (nombre, product_id))

        if data_type == "2":
            descripcion = new_data.capitalize().strip()
            cursor.execute("UPDATE productos SET descripcion = ? WHERE id = ?", (descripcion, product_id))

        if data_type == "3":
            cantidad = new_data
            cursor.execute("UPDATE productos SET cantidad = ? WHERE id = ?", (cantidad, product_id))

        if data_type == "4":
            precio = new_data
            cursor.execute("UPDATE productos SET precio = ? WHERE id = ?", (precio, product_id))

        if data_type == "5":
            categoria = new_data.capitalize().strip()
            cursor.execute("UPDATE productos SET categoria = ? WHERE id = ?", (categoria, product_id))

        connection.commit()
        return

    except sqlite3.Error as e:
        connection.rollback()
        print(f"Error al actualizar el producto. Error: {e}.")

# update_product_name(1, "Polenta fina")

def report_low_stock(limite):
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
        low_stock_products = cursor.fetchall()
        return low_stock_products

    except OverflowError:
        print("El valor ingresado es demasiado grande.")
        return None
    except sqlite3.Error as e:
        print(f"Error al generar el reporte de bajo stock. Detalle del error: {e}")
        return None

def delete_product(product_id):
    cursor = connection.cursor()

    try:
        cursor.execute("BEGIN TRANSACTION")
        cursor.execute("DELETE FROM productos WHERE id = ?", (product_id,))
        product_name = cursor.fetchall() # retorna una lista vacia si se elimina correctamente
        connection.commit()
        return product_name

    except sqlite3.Error as e:
        connection.rollback()
        print(f"Error al eliminar el producto. Error: {e}.")
        return None

# delete_product(4)

# connection.close()