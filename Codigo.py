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
    print("Conexxion fallida")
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
    orden = "UPDATE Producto SET nombre_producto=%s, cantidad=%s, precio=%s, id_proveedor=%s WHERE id_producto=%s"
    datos = (nuevo_nombre, nueva_cantidad, nuevo_precio, nuevo_id_prov, id_producto)
    cursor.execute(orden, datos)
    conexion.commit()
    print("Producto modificado con éxito.")



def crear_producto():
    try: #El try es para que el usurio al momento de ingresar los datos no se equivoque de tipo de dato, si lo hace el except le dira que se equivoco y no se guardara nada
        nombre = input("Nombre del producto: ")
        cantidad = int(input("Cantidad en inventario: "))
        precio = float(input("Precio: "))
        id_prov = int(input("ID del proveedor : "))
    except ValueError:
        print("Error! Por favor ingresa valores que sean válidos.")
        return
    orden = "INSERT INTO Producto (nombre_producto, cantidad, precio, id_proveedor) VALUES (%s, %s, %s, %s)"
    datos = (nombre, cantidad, precio, id_prov)
    cursor.execute(orden, datos)
    conexion.commit()
    print("Listo, guardado con ID:", cursor.lastrowid)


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






#-------------------------------Zona de ventas-------------------------------




#-------------------------------Menú principal-------------------------------
while True:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Gestionar productos")
    print("2. Proveedores")
    print("3 Empleados")
    print("4. Zona de Cobro (Ventas)")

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
        crear_proveedor()