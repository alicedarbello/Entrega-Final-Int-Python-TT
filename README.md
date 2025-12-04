# Sistema de Gestión de Inventario de Productos

## Descripción del Proyecto

Sistema interactivo desarrollado en Python para la gestión de un inventario de productos. Permite registrar, buscar, actualizar, eliminar y generar reportes de productos almacenados en una base de datos SQLite.

## Características Principales

✅ **Registrar productos** - Añade nuevos productos a la base de datos con validación de datos duplicados.

✅ **Visualizar productos** - Muestra todos los productos registrados o busca por nombre y categoría.

✅ **Actualizar productos** - Modifica datos de productos existentes (nombre, descripción, cantidad, precio, categoría).

✅ **Eliminar productos** - Elimina productos de la base de datos con confirmación del usuario.

✅ **Reporte de bajo stock** - Genera un reporte de productos cuya cantidad es igual o inferior a un límite especificado por el usuario.

✅ **Interfaz colorida** - Utiliza `colorama` para mejorar la experiencia visual en la terminal.

## Estructura de la Base de Datos

### Tabla: `productos`

| Columna | Tipo | Descripción |
|---------|------|-------------|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | Identificador único del producto |
| `nombre` | TEXT NOT NULL | Nombre del producto |
| `descripcion` | TEXT | Breve descripción del producto |
| `cantidad` | INTEGER NOT NULL CHECK (>= 0) | Cantidad disponible |
| `precio` | REAL NOT NULL | Precio del producto |
| `categoria` | TEXT | Categoría del producto |

## Estructura de Archivos

```
.
├── database.py           # Funciones de conexión y creación de tablas
├── inventario_crud.py    # Operaciones CRUD (Create, Read, Update, Delete)
├── utilities.py          # Funciones de validación de entrada
├── main.py               # Menú principal e interfaz de usuario
├── inventario.db         # Base de datos SQLite (se crea automáticamente)
└── README.md             # Este archivo, descripción sobre el programa.
```

## Requisitos

- Python 3.7+
- SQLite3 (incluido en Python)
- colorama (para colores en la terminal)

### Instalación de dependencias

```bash
pip install colorama
```

## Uso

### Ejecución del programa

```bash
python main.py
```

### Menú Principal

```
=== Sistema de Gestión de Productos ===
1. Registrar producto
2. Buscar productos
3. Actualizar dato de un producto
4. Eliminar un producto
5. Reportar producto con bajo stock
6. Salir
```

### Opciones Detalladas

#### 1. Registrar Producto
- Ingresa nombre, descripción, cantidad, precio y categoría
- Valida que el producto no exista previamente
- Confirma el registro exitoso

#### 2. Buscar Productos
- Opción 1: Mostrar todos los productos registrados
- Opción 2: Buscar por nombre del producto
- Opción 3: Buscar por categoría

#### 3. Actualizar Producto
- Busca el producto por nombre
- Selecciona el ID del producto a actualizar
- Elige qué dato deseas modificar (nombre, descripción, cantidad, precio o categoría)
- Valida que los nuevos datos sean únicos (solo nombre)

#### 4. Eliminar Producto
- Busca el producto por nombre
- Selecciona el ID del producto a eliminar
- Solicita confirmación antes de eliminar

#### 5. Reporte de Bajo Stock
- Ingresa un límite de cantidad
- Muestra todos los productos con cantidad ≤ al límite especificado

## Validaciones Implementadas

✔️ **Campos obligatorios** - Los campos de texto no pueden estar vacíos

✔️ **Tipos de datos** - Valida que números sean numéricos y precios sean decimales positivos

✔️ **Duplicados** - Impide registrar productos con nombres duplicados

✔️ **Números negativos** - No permite cantidades o precios negativos

✔️ **Desbordamiento** - Captura errores cuando se ingresan números demasiado grandes

✔️ **ID válidos** - Verifica que el ID ingresado exista en la base de datos

## Módulos Utilizados

### database.py
- `connect_db(database)` - Conecta a la base de datos SQLite
- `create_table(connection)` - Crea la tabla `productos` si no existe

### inventario_crud.py
- `insert_products(producto)` - Inserta un nuevo producto
- `show_all_products()` - Recupera todos los productos
- `search_product(product_data, type)` - Busca productos por nombre, categoría o ID
- `update_product_name(product_id, new_data, data_type)` - Actualiza datos de un producto
- `delete_product(product_id)` - Elimina un producto
- `report_low_stock(limite)` - Genera reporte de bajo stock

### utilities.py
- `get_input_validado(prompt, tipo)` - Valida y obtiene entrada del usuario según el tipo (texto, número, precio)

### main.py
- Interfaz de usuario principal
- Flujo de control del menú
- Gestión de opciones del usuario

## Ejemplo de Uso

```
=== Sistema de Gestión de Productos ===
1. Registrar producto
...
--> Digite una opción (1-6): 1

=== 1- Registro de Nuevo Producto ===
Nombre del producto: Harina de trigo
Descripción del producto: Tipo 00
Cantidad del producto: 300
Precio del producto ($0.00): $1900
Categoría del producto: Harinas

Producto registrado exitosamente!!!
Nombre: Harina De Trigo, Descripción: Tipo 00, Cantidad: 300, Precio: $1900.0, Categoría: Harinas.
```

## Manejo de Errores

El programa captura y maneja los siguientes tipos de errores:

- `sqlite3.Error` - Errores de base de datos
- `OverflowError` - Números demasiado grandes para SQLite
- `ValueError` - Entrada de datos inválida


## Autor

Desarrollado como proyecto final del curso de Iniciación con Python de **Talento Tech** (Agencia de Habilidades para el Futuro de la Ciudad de Buenos Aires)

## Licencia

Este proyecto es de uso libre para fines educativos.

---

**Última actualización:** Diciembre 3, 2025