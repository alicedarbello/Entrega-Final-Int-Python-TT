import sqlite3

# CREAR BASE DE DATOS SI NO EXISTE / CREAR CONEXIÓN A LA BASE  DE DATOS SI YA EXISTE
def connect_db(database):

    connection = None

    try:
        connection = sqlite3.connect(database)
        print(f"Conexión exitosa a la base de datos '{database}'.")

    except sqlite3.Error as e:
        print(f"No fue posible establecer la conexión a la base de datos. {e}")
    
    return connection

# CREAR TABLA PASANDO LA CONEXIÓN A LA DB COMO PARAMETRO
def create_table(connection):
    
    cursor = connection.cursor()

    try:
        connection.execute("BEGIN TRANSACTION")
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT, 
                cantidad INTEGER NOT NULL CHECK (cantidad >= 0),
                precio REAL NOT NULL,
                categoria TEXT
                );
            ''')
        connection.commit()
        print("Tabla 'productos' creada exitosamente.")

    except sqlite3.Error as e:

        connection.rollback()

        print(f"Error al crear tabla, {e}")






