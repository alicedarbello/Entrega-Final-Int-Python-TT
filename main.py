import inventario_crud as crud
from colorama import Fore, init
from utilities import get_input_validado

# INICIALIZAR COLORAMA
init(autoreset=True)

# MENU DE OPCIONES
while True:
    print("\n=== Sistema de Gestión de Productos ===")
    print("1. Registrar producto")
    print("2. Buscar productos")
    print("3. Actualizar dato de un producto")
    print("4. Eliminar un producto")
    print("5. Reportar producto con bajo stock")
    print("6. Salir")

    # ELECCIÓN DEL USUARIO
    user_input = input("--> Digite una opción (1-6): ").strip()
    if user_input not in ["1", "2", "3", "4", "5", "6", ""]:
        print(Fore.RED + "Opción inválida. Por favor, ingrese un número de 1 al 6.")
        continue

    # OPCIÓN 1 - REGISTRAR PRODUCTOS
    if user_input == "1":
        while True:
            print("\n=== 1- Registro de Nuevo Producto ===")
            nombre = get_input_validado("Nombre del producto: ", "texto")
            descripcion = get_input_validado("Descripción del producto: ", "texto")
            cantidad = get_input_validado("Cantidad del producto: ", "numero")
            precio = get_input_validado("Precio del producto ($0.00): $", "precio")
            categoria = get_input_validado("Categoría del producto: ", "texto")

            datos_producto = (nombre, descripcion, cantidad, precio, categoria)
            # PRIMERO, VERIFICAR SI EL PRODUCTO YA EXISTE
            product_exists = crud.search_product(nombre, "nombre")
            if product_exists: # SI LA LISTA TIENE ELEMENTOS DEVUELVE TRUE
                print(Fore.RED + f"El producto '{nombre}' ya existe en la base de datos.")
            else: # SI EL PRODUCTO NO EXISTE, LA LISTA ESTÁ VACIA Y ENTRA EN EL ELSE PARA INSERTAR EL PRODUCTO
                is_insert = crud.insert_products(datos_producto)
                if is_insert: # SI SE INSERTÓ CORRECTAMENTE
                    print(Fore.GREEN + "\nProducto registrado exitosamente!!!")
                    print(f"Nombre: {nombre}, Descripción: {descripcion}, Cantidad: {cantidad}, Precio: ${precio}, Categoría: {categoria}.")
                else: # SI HUBO UN ERROR AL INSERTAR
                    print(Fore.RED + "No se pudo registrar el producto. Intente nuevamente.")

            menu_back = input("\nVolver al menu principal (S/n)? ").strip().upper()
            if menu_back in ["S", ""]:
                break
        
    # OPCIÓN 2 - BUSCAR PRODUCTOS
    if user_input == "2":
        while True:
            print("\n=== 2- Buscar productos ===")
            print("1- Mostrar todos los productos.")
            print("2- Buscar producto por nombre.")
            print("3- Buscar producto por categoria.")
            print("Presiona enter para volver al menu principal.")
            search_input = input("\n--> Digite una opción: ").strip()
            # 1- MOSTRAR TODOS LOS PRODUCTOS
            if search_input == "1":
                get_all_products = crud.show_all_products()
                if get_all_products:
                    print("\n=== Lista de Productos ===")
                    for product in get_all_products:
                        print(f"ID: {product[0]}, Nombre: {product[1]}, Descripcion: {product[2]}, Cantidad: {product[3]}, Precio: {product[4]}, Categoria: {product[5]}.")
                else:
                    print(Fore.RED + "No hay productos registrados.")

                # VOLVER AL MENU ANTERIOR: SI O ENTER PARA SALIR
                menu_back = input("\nVolver al menu principal (S/n)? ").strip().upper()
                if menu_back in ["S", ""]:
                    break
                
            # 2- BUSCAR POR NOMBRE
            elif search_input == "2":
                search_name = get_input_validado("\n--> Digite el nombre del producto: ", "texto")
                product_name_exists = crud.search_product(search_name, "nombre")
                if product_name_exists:
                    print("\n=== Producto(s) encontrado(s): ===")
                    for product in product_name_exists:
                        print(f"ID: {product[0]}, Nombre: {product[1]}, Descripcion: {product[2]}, Cantidad: {product[3]}, Precio: {product[4]}, Categoria: {product[5]}.")

                else:
                    print(Fore.RED + f"'{search_name}' no encontrado. Intenta de nuevo.")   
                menu_back = input("\nVolver al menu principal (S/n)? ").strip().upper()
                if menu_back in ["S", ""]:
                    break

            # BUSCAR POR CATEGORIA
            elif search_input == "3":
                search_categoria = get_input_validado("\n--> Digite la categoria: ")
                category_exists = crud.search_product(search_categoria, "categoria")
                if category_exists:
                    print("\n=== Producto(s) encontrado(s): ===")
                    for product in category_exists:
                        print(f"ID: {product[0]}, Nombre: {product[1]}, Descripcion: {product[2]}, Cantidad: {product[3]}, Precio: {product[4]}, Categoria: {product[5]}.")

                else:
                    print(Fore.RED + f"'{search_categoria}' no encontrado :(. Intenta de nuevo.")   
                menu_back = input("\nVolver al menu principal (S/n)? ").strip().upper()
                if menu_back in ["S", ""]:
                    break
            elif search_input == "":
                print(Fore.BLUE + "\nVolviendo al menú principal...")
                break
            else:
                print(Fore.RED + "Opción inválida. Intente de nuevo.")
                continue
                
    # OPCIÓN 3 - ACTUALIZAR DATOS DE UN PRODUCTO
    if user_input == "3":
        print("\n=== 3- Actualizar productos ===")
        while True:
            search_name = get_input_validado("\n--> Primero, digite el nombre del producto: ", "texto")

            product_found = crud.search_product(search_name, "nombre")

            if product_found: # SI LA LISTA TIENE ELEMENTOS DEVUELVE TRUE
                print("\n=== Producto(s) buscado(s): ===")
                for product in product_found:
                    print(f"ID: {product[0]}, Nombre: {product[1]}, Descripcion: {product[2]}, Cantidad: {product[3]}, Precio: {product[4]}, Categoria: {product[5]}.")
            
            if not product_found: # SI LA LISTA ESTÁ VACIA DEVUELVE TRUE
                print(Fore.RED + f"'{search_name}' no encontrado :(. Intenta de nuevo.")
                continue
            
            get_id = get_input_validado("\n--> Digite el ID del producto a actualizar: ", "numero")

            search_byid = crud.search_product(get_id, "numero")

            if not search_byid:
                print(Fore.RED + f"El ID '{get_id}' no existe.")
                continue

            while True:
                print(f"\n=== Actualizar datos de {search_name} ===")
                print("1. Nombre | 2. Descripción | 3. Cantidad | 4. Precio | 5. Categoria | ENTER PARA SALIR")  
                get_type = input("\n--> Digite el tipo de dato a actualizar (1-5): ").strip()

                if get_type in ["1", "2", "3", "4", "5"]:
                    if get_type == "3":
                        get_new_data = get_input_validado("\n--> Digite la nueva cantidad para el producto: ", "numero")
                    elif get_type == "4":
                        get_new_data = get_input_validado("\n--> Digite el nuevo precio para el producto: ", "precio")
                    elif get_type == "1":
                        get_new_data = get_input_validado("\n--> Digite el nuevo nombre para el producto: ", "texto")
                        nombre_exists = crud.search_product(get_new_data, "nombre")
                        if nombre_exists: 
                            print(Fore.RED + f"El nombre '{get_new_data}' ya existe. Intente con otro nombre.")
                            continue
                    else:
                        get_new_data = input("\n--> Digite el nuevo dato para el producto: ")

                    crud.update_product_name(get_id, get_new_data, get_type)
                    print(Fore.GREEN + "\nProducto actualizado exitosamente!")
                    
                    update_again = input("\nActualizar otro dato (S/n)? ").strip().upper()
                    if update_again not in ["S", ""]:
                        break
                elif get_type == "":
                    break
                else:
                    print(Fore.RED + "Opción inválida.")
                    continue
            break
        
    # OPCIÓN 4 - ELIMINAR PRODUCTO
    if user_input == "4":
        print("\n=== 4- Eliminar productos ===")
        while True:
            search_name = get_input_validado("\n--> Primero, digite el nombre del producto: ", "texto")

            product_found = crud.search_product(search_name, "nombre")

            if product_found: # SI LA LISTA TIENE ELEMENTOS DEVUELVE TRUE
                print("\n=== Producto(s) buscado(s): ===")
                for product in product_found:
                    print(f"ID: {product[0]}, Nombre: {product[1]}, Cantidad: {product[3]}, Precio: {product[4]}.")
            
            if not product_found: # SI LA LISTA ESTÁ VACIA DEVUELVE FALSE
                print(Fore.RED + f"'{search_name}' no encontrado :(. Intenta de nuevo.")
                continue
            
            get_id = get_input_validado("\n--> Digite el ID del producto a eliminar: ", "numero")

            search_byid = crud.search_product(get_id, "numero")

            if not search_byid:
                print(Fore.RED + f"El ID '{get_id}' no existe.")
                continue

            confirm_delete = input(Fore.BLUE + f"¿Está seguro que desea eliminar el producto '{get_id}': '{search_name}'? (S/n): ").upper()
            if confirm_delete in ["S", ""]:
                crud.delete_product(get_id)
                print(Fore.GREEN + "Producto eliminado exitosamente.")
            else:
                print(Fore.RED + "Operación de eliminación cancelada.")

            delete_continue = input("Eliminar otro producto (S/n)? ").upper()
            if delete_continue not in ["S", ""]:
                break

    # OPCIÓN 5 - REPORTAR PRODUCTOS CON BAJO STOCK
    if user_input == "5":
        print("\n=== 5- Reporte de productos con bajo stock ===")
        while True:
            # USUARIO DEFINE EL LIMITE PARA STOCK BAJO
            limite = get_input_validado("--> Digite el límite de stock para mostrar los productos: ", "numero")
            low_stock_products = crud.report_low_stock(limite)
            
            if low_stock_products:
                print(f"\n=== Productos con bajo stock (menos de {limite} unidades) ===")
                for product in low_stock_products:
                    print(f"ID: {product[0]}, Nombre: {product[1]}, Cantidad: {product[3]}, Precio: {product[4]}.")
            else:
                print(Fore.RED + f"No hay productos con stock menor a {limite} unidades.")
            
            menu_back = input("\nVolver al menu principal (S/n)? ").strip().upper()
            if menu_back in ["S", ""]:
                break

    # OPCIÓN 6 - SALIR DEL PROGRAMA
    if user_input == "6" or user_input == "":
        crud.connection.close()
        print(Fore.BLUE + "---------------------------------------")
        print(Fore.BLUE + "Saliendo del programa. ¡Hasta luego!")
        print(Fore.BLUE + "---------------------------------------")
        break



