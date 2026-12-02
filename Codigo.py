import mysql.connector

conexion = mysql.connector.connect(
    host ="localhost",
    user = "root",
    password = "Mysql2026",
    database = "nexfood_sql"
)
if conexion.is_connected():
    print("¡Conexion Exitosa!")
else:
    print("Conexión fallida")
cursor = conexion.cursor()


#----------------Zona de productos----------------
def modificar_producto():
    try:
        id_producto = int(input("ID del producto a modificar:\n "))
        nuevo_nombre = input("Nuevo nombre del producto:\n ")
        nueva_cantidad = int(input("Nueva cantidad en inventario:\n "))
        nuevo_precio = float(input("Nuevo precio: \n"))
        nuevo_id_prov = int(input("Nuevo ID del proveedor:\n "))
    except ValueError:
        print("Error! Por favor ingresa valores que sean válidos.")
        return

    try: #Atrapa el error si el nuevo ID de proveedor no existe
        orden = "UPDATE Producto SET nombre_producto=%s, cantidad=%s, precio=%s, id_proveedor=%s WHERE id_producto=%s"
        datos = (nuevo_nombre, nueva_cantidad, nuevo_precio, nuevo_id_prov, id_producto)
        cursor.execute(orden, datos)
        conexion.commit()
        print("Producto modificado con éxito.")
    except mysql.connector.Error:
        print("Error! El ID del proveedor no existe. Verifica los proveedores primero.")


def crear_producto():
    try: #El try es para que el usurio al momento de ingresar los datos no se equivoque de tipo de dato, si lo hace el except le dira que se equivoco y no se guardara nada
        nombre = input("Nombre del producto: ")
        cantidad = int(input("Cantidad en inventario: "))
        precio = float(input("Precio: "))
        id_prov = int(input("ID del proveedor : "))
    except ValueError:
        print("Error! Por favor ingresa valores que sean válidos.")
        return

    try: #Si el ID del proveedor no existe en la tabla Proveedor, atrapa el error de MySQL sin cerrar el programa
        orden = "INSERT INTO Producto (nombre_producto, cantidad, precio, id_proveedor) VALUES (%s, %s, %s, %s)"
        datos = (nombre, cantidad, precio, id_prov)
        cursor.execute(orden, datos)
        conexion.commit()
        print("Listo, guardado con ID:", cursor.lastrowid)
    except mysql.connector.Error:
        print("Error! El ID del proveedor no existe. Verifica los proveedores primero.")


def ver_productos():
    orden = "SELECT * FROM Producto"
    cursor.execute(orden)
    productos = cursor.fetchall()
    print("lista de productos\n")
    for p in productos:
        print(f"\nID: {p[0]} | Nombre:{p[1]} | Stock: {p[2]} | Precio: ${p[3]} | Proveedor: {p[4]}") #los numeros son las pociones y siempre en python se comienza desde 0


def eliminar_producto():
    try:
        id_producto = int(input("ID del producto a eliminar:\n "))
    except ValueError:
        print("Error! Por favor, ingrese un ID válido.")
        return
    orden = "DELETE FROM Producto WHERE id_producto=%s"
    cursor.execute(orden, (id_producto,))
    conexion.commit()
    print("Producto eliminado con éxito.")
#-------------------------------Zona de proveedores-------------------------------
#Crear proveedor 1
def crear_proveedor():
    try:
        nombre = input("Nombre del proveedor: ")
        telefono = input("Teléfono del proveedor: ")
        correo = input("Correo electrónico del proveedor: ")
    except ValueError:
        print("Error! Por favor ingresa valores que sean válidos.")
        return
    orden = "INSERT INTO Proveedor (nombre_proveedor, telefono, correo, id_proveedor) VALUES (%s, %s, %s, %s)"
    datos = (nombre, telefono, correo, None)  # Se pone none para que la base de datos con el autoincremento genere el id_proveedor automáticamente
    cursor.execute(orden, datos)
    conexion.commit()
    print("Proveedor creado con éxito con ID:", cursor.lastrowid)

#Modificar proveedor 2
def modificar_proveedor():
    try:
        respuesta = int(input("Ingrese el ID del proveedor que desea modificar: "))
        nuevo_nombre = input("Ingrese el nuevo nombre del proveedor: ")
        nuevo_telefono = input("Ingrese el nuevo teléfono del proveedor: ")
        nuevo_correo = input("Ingrese el nuevo correo electrónico del proveedor: ")
    except ValueError:
        print("Error! Por favor ingresa valores que sean válidos.")
        return
    orden = "UPDATE Proveedor SET nombre_proveedor=%s, telefono=%s, correo=%s WHERE id_proveedor=%s"
    datos = (nuevo_nombre, nuevo_telefono, nuevo_correo, respuesta)
    cursor.execute(orden, datos)
    conexion.commit()
    print("Proveedor modificado con éxito.")
#Ver proveedores 3
def ver_proveedores():
    orden = "SELECT * FROM Proveedor"
    cursor.execute(orden)
    proveedores = cursor.fetchall()
    print("Lista de proveedores:\n")
    for p in proveedores:
        print(f"\nID: {p[0]} | Nombre: {p[1]} | Teléfono: {p[2]} | Correo: {p[3]}")
#Eliminar proveedor 4  
def eliminar_proveedor():
    try:
        id_proveedor = int(input("ID del proveedor a eliminar:\n "))
    except ValueError:
        print("Error! Por favor, ingrese un ID válido.")
        return
    orden = "DELETE FROM Proveedor WHERE id_proveedor=%s"
    cursor.execute(orden, (id_proveedor,))
    conexion.commit()
    print("Proveedor eliminado con éxito.")

#-------------------------------Zona de empleados-------------------------------

#Crear empleado 1
def crear_empleado():
    try:
        nombre = input("Nombre del empleado: ")
        puesto = input("Puesto del empleado: ")
        telefono = input("Teléfono del empleado: ")
        correo = input("Correo electrónico del empleado: ")
    except ValueError:
        print("Error! Por favor ingresa valores que sean válidos.")
        return
    orden = "INSERT INTO Empleado (nombre_empleado, puesto, telefono, correo) VALUES (%s, %s, %s, %s)"
    datos = (nombre, puesto, telefono, correo)
    cursor.execute(orden, datos)
    conexion.commit()
    print("Empleado creado con éxito con ID:", cursor.lastrowid)

#Ver empleados 2
def ver_empleados():
    orden = "SELECT * FROM Empleado"
    cursor.execute(orden)
    empleados = cursor.fetchall()
    print("Lista de empleados:\n")
    for e in empleados:
        print(f"\nID: {e[0]} | Nombre: {e[1]} | Puesto: {e[2]} | Teléfono: {e[3]} | Correo: {e[4]}")

#Modificar empleado 3
def modificar_empleado():
    try:
        id_empleado = int(input("Ingrese el ID del empleado que desea modificar: "))
        nuevo_nombre = input("Ingrese el nuevo nombre del empleado: ")
        nuevo_puesto = input("Ingrese el nuevo puesto del empleado: ")
        nuevo_telefono = input("Ingrese el nuevo teléfono del empleado: ")
        nuevo_correo = input("Ingrese el nuevo correo electrónico del empleado: ")
    except ValueError:
        print("Error! Por favor ingresa valores que sean válidos.")
        return
    orden = "UPDATE Empleado SET nombre_empleado=%s, puesto=%s, telefono=%s, correo=%s WHERE id_empleado=%s"
    datos = (nuevo_nombre, nuevo_puesto, nuevo_telefono, nuevo_correo, id_empleado)
    cursor.execute(orden, datos)
    conexion.commit()
    print("Empleado modificado con éxito.")

#Eliminar empleado 4
def eliminar_empleado():
    try:
        id_empleado = int(input("ID del empleado a eliminar:\n "))
    except ValueError:
        print("Error! Por favor, ingrese un ID válido.")
        return
    orden = "DELETE FROM Empleado WHERE id_empleado=%s"
    cursor.execute(orden, (id_empleado,))
    conexion.commit()
    print("Empleado eliminado con éxito.")


#-------------------------------Zona de ventas-------------------------------

def ver_metodos_pago():
    try: #Intenta consultar la tabla metodopago (o metodo_pago si tiene guion bajo)
        cursor.execute("SELECT * FROM metodopago")
    except mysql.connector.Error:
        try:
            cursor.execute("SELECT * FROM metodo_pago")
        except mysql.connector.Error:
            print("Error! No se pudo consultar la tabla de métodos de pago.")
            return
    metodos = cursor.fetchall()
    print("\nMétodos de pago disponibles:")
    for m in metodos:
        print(f"ID: {m[0]} | Método: {m[1]}")
    print()


def crear_cobro():
    try:
        id_empleado = int(input("ID del empleado: "))
        ver_mp = input("¿Deseas ver los métodos de pago disponibles? (s/n): ").strip().lower()
        if ver_mp == "s":
            ver_metodos_pago()
        id_metodopago = int(input("ID del método de pago: "))
    except ValueError:
        print("Error! Por favor ingresa valores que sean válidos.")
        return

    try: #Atrapa el error si el ID del empleado o del método de pago no existe
        # 1. Creamos el cobro primero con total en 0 para obtener su folio (id_cobro)
        orden_cobro = "INSERT INTO cobro (fecha_cobro, fecha_pagorealizado, total_pagar, id_empleado, id_metodopago) VALUES (CURDATE(), CURDATE(), 0, %s, %s)"
        cursor.execute(orden_cobro, (id_empleado, id_metodopago))
        id_cobro = cursor.lastrowid
    except mysql.connector.Error:
        print("Error! El ID del empleado o del método de pago no existe.")
        return

    total_final = 0

    # 2. Ciclo para agregar todos los productos que quiera el cliente
    while True:
        try:
            id_producto = int(input("\nID del producto a vender (escribe 0 para terminar la venta): "))
            if id_producto == 0:
                break
            cantidad_vendida = int(input("Cantidad a vender: "))
            if cantidad_vendida <= 0:
                print("Error! La cantidad debe ser mayor a 0.")
                continue #El continue se pone para que si alguien ingresa un valor mal lo regrese al inicio del ciclo y no se guarde nada
        except ValueError:
            print("Error! Ingresa solo números.")
            continue

        cursor.execute("SELECT nombre_producto, precio, cantidad FROM Producto WHERE id_producto=%s", (id_producto,))
        prod = cursor.fetchone()

        if not prod: #si no existe el producto, prod sera None y entrara en este if
            print("Error! Ese producto no existe.")
            continue

        nombre_prod = prod[0]
        precio = prod[1]
        stock = prod[2]

        if cantidad_vendida > stock:
            print("Error! No hay suficiente stock.")
            continue

        subtotal = precio * cantidad_vendida
        total_final = total_final + subtotal

        # Guardar este producto en detallecobro
        orden_detalle = "INSERT INTO detallecobro (identificacion_cobro, id_producto, cantidad_vendida, subtotal) VALUES (%s, %s, %s, %s)"
        cursor.execute(orden_detalle, (id_cobro, id_producto, cantidad_vendida, subtotal))

        # Restar del inventario
        orden_stock = "UPDATE Producto SET cantidad = cantidad - %s WHERE id_producto = %s"
        cursor.execute(orden_stock, (cantidad_vendida, id_producto))

        print(f"Producto agregado: {nombre_prod} | Subtotal: ${subtotal} | Total acumulado: ${total_final}")

    # 3. Al terminar el ciclo, actualizamos el total final en el cobro y guardamos todo
    cursor.execute("UPDATE cobro SET total_pagar = %s WHERE identificacion_cobro = %s", (total_final, id_cobro))
    conexion.commit()
    print(f"\n¡Cobro terminado! Folio: {id_cobro} | Total a pagar: ${total_final}")


def ver_cobros():
    orden = "SELECT * FROM cobro"
    cursor.execute(orden)
    cobros = cursor.fetchall()
    print("Lista de cobros:\n")
    for c in cobros:
        print(f"\nFolio: {c[0]} | Fecha: {c[1]} | Total: ${c[3]} | Empleado: {c[4]} | Método Pago: {c[5]}")


def eliminar_cobro():
    try:
        id_cobro = int(input("Folio (ID) del cobro a eliminar:\n "))
    except ValueError:
        print("Error! Por favor, ingrese un ID válido.")
        return
    # Primero se borra el detalle por la llave foránea, luego el cobro
    cursor.execute("DELETE FROM detallecobro WHERE identificacion_cobro=%s", (id_cobro,))
    cursor.execute("DELETE FROM cobro WHERE identificacion_cobro=%s", (id_cobro,))
    conexion.commit()
    print("Cobro eliminado con éxito.")
    


#-------------------------------Menú principal-------------------------------
while True:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Gestionar productos")
    print("2. Proveedores")
    print("3. Empleados")
    print("4. Zona de Cobro (Ventas)")
    print("5. Salir")

    opcion_principal = input("Elige una opción:\n").strip()

    if opcion_principal == "1":
        while True:
            print("\n--- MENÚ NEXFOOD ---")
            print("1. Crear producto")
            print("2. Ver productos")
            print("3. Modificar producto")
            print("4. Eliminar producto")
            print("5. Salir")


            opcion = input("Elige una opción:\n").strip()


            if opcion == "1":
                crear_producto()
            elif opcion == "2":
                ver_productos()
            elif opcion == "3":
                modificar_producto()
            elif opcion == "4":
                eliminar_producto()
            elif opcion == "5":
                print("Saliendo del sistema...")
                break
            else:
                print("Opción no válida, intenta de nuevo.")
        
    elif opcion_principal == "2":
        while True:
            print("\n--- MENÚ PROVEEDORES ---")
            print("1. Crear proveedor")
            print("2. Ver proveedores")
            print("3. Modificar proveedor")
            print("4. Eliminar proveedor")
            print("5. Salir")

            opcion_proveedor = input("Elige una opción:\n").strip()

            if opcion_proveedor == "1":
                crear_proveedor()
            elif opcion_proveedor == "2":
                ver_proveedores()
            elif opcion_proveedor == "3":
                modificar_proveedor()
            elif opcion_proveedor == "4":
                eliminar_proveedor()
            elif opcion_proveedor == "5":
                print("Saliendo del sistema...")
                print("Ingresando al Menú principal...")
                break
            else:
                print("Opción no válida, intenta de nuevo.")
    elif opcion_principal == "3":
        while True:
            print("\n--- MENÚ EMPLEADOS ---")
            print("1. Crear empleado")
            print("2. Ver empleados")
            print("3. Modificar empleado")
            print("4. Eliminar empleado")
            print("5. Salir")

            opcion_empleado = input("Elige una opción:\n").strip()

            if opcion_empleado == "1":
                crear_empleado()
            elif opcion_empleado == "2":
                ver_empleados()
            elif opcion_empleado == "3":
                modificar_empleado()
            elif opcion_empleado == "4":
                eliminar_empleado()
            elif opcion_empleado == "5":
                print("regresando al Menú principal...")
                break
            else:
                print("Opción no válida, intenta de nuevo.")

    elif opcion_principal == "4":
        while True:
            print("\n--- MENÚ COBROS ---")
            print("1. Crear cobro")
            print("2. Ver cobros")
            print("3. Eliminar cobro")
            print("4. Salir")

            opcion_cobro = input("Elige una opción:\n").strip()

            if opcion_cobro == "1":
                crear_cobro()
            elif opcion_cobro == "2":
                ver_cobros()
            elif opcion_cobro == "3":
                eliminar_cobro()
            elif opcion_cobro == "4":
                print("Ingresando al Menú principal...")
                break
            else:
                print("Opción no válida, intenta de nuevo.")

    elif opcion_principal == "5":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción no válida, intenta de nuevo.")