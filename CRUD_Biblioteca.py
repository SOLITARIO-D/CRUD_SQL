#Importa la librería que permite conectar Python con MySQL
import mysql.connector

# Conexión a MySQL
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="biblioteca_db"
)

# Crea un cursor, que sirve para enviar instrucciones SQL desde Python hacia MySQL.
cursor = conexion.cursor()

# Catalogo = [] Esta lista la eliminar
# Muestra un mensaje de bienvenida

print("\n 📚 Bienvenido al Sistema de Gestión de Biblioteca\n📘")

# Bucle principal del sistema
while True:
    print("Seleccione una opción:")
    print("1. Agregar un libro")
    print("2. Eliminar un libro")
    print("3. Mostrar catálogo de libros")
    print("4. Salir")

    # Solicita la opción del usuario
    opcion = input("Ingrese el número de la opción deseada: ").strip()

 # Opcion 1: Agregar Libro
    if opcion == "1":
        libro = input("Ingrese el nombre del libro a agregar: ").strip()
        if libro:
            sql = "INSERT INTO libros (nombre) VALUES (%s)"
            valores = (libro,)
            #Ejecuta la instrucción SQL usando el valor ingresado por el usuario.
            cursor.execute(sql, valores)
            #Guarda definitivamente el cambio en la base de datos.
            conexion.commit()
            print(f"✅ Libro '{libro}' agregado al catálogo.\n")
        else:
            print("⚠ No puede agregar un libro vacío.\n")
 # Opcion 2: Eliminar Libro
    elif opcion == "2":
        libro = input("Ingrese el nombre del libro a eliminar: ").strip()
 #if libro in catalogo:
    #Prepara la instrucción SQL para eliminar el libro que coincida con el nombre.
        sql = "DELETE FROM libros WHERE nombre = %s"
        valores = (libro,)
        #Ejecuta la instrucción para eliminar el libro.
        cursor.execute(sql, valores)
        #Guarda el cambio en la base de datos.
        conexion.commit()
        #Verifica si se eliminó al menos un registro.
        if cursor.rowcount > 0:
            print(f"🗑 Libro '{libro}' eliminado del catálogo.\n")
        else:
            print(f"⚠ El libro '{libro}' no se encuentra en el catálogo.\n")

    elif opcion == "3":
        #Ejecuta una consulta para obtener todos los libros registrados.
        cursor.execute("SELECT id, nombre FROM libros")
        #Guarda todos los resultados obtenidos en la variable libros.
        libros = cursor.fetchall()
        #Verifica si no hay libros registrados.
        if len(libros) == 0:
            print("📖 El catálogo está vacío. No hay libros registrados.\n")
        else:
            print("\n📚 Catálogo de Libros:")
            #Recorre uno por uno los libros obtenidos de MySQL.
            for libro in libros:
                #Muestra el id y el nombre del libro.
                #libro[0] representa el ID.
                #libro[1] representa el nombre.
                print(f"{libro[0]}. {libro[1]}")
            print()

    elif opcion == "4":
        print("👋 Gracias por usar el sistema de biblioteca. ¡Hasta pronto!")
        #Rompe el ciclo while y finaliza el menú.
        break

    else:
        print("❌ Opción inválida. Ingrese un número del 1 al 4.\n")
#Cierra el cursor.
cursor.close()
#Cierra la conexión con MySQL.
conexion.close()