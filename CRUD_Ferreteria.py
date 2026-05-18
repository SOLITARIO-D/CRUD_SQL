# Sistema de Gestión de Productos de Construcción – Ferretería
# DRCS
#Importa la librería que permite conectar Python con MySQL
import mysql.connector

# Conexión a MySQL
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="ferreteria_db"
)

# Crea un cursor, que sirve para enviar instrucciones SQL desde Python hacia MySQL.
cursor = conexion.cursor()

# Clase Ferretería
print("🛠️ GESTIÓN DE INVENTARIO: PRODUCTOS DE CONSTRUCCIÓN ⚒️")

# Menú de Opciones
while True :
  print('---------- Inventario --------------')
  print(' 1. Agregar Productos ➕')
  print(' 2. Eliminar Productos ➖')
  print(' 3. Visualizar Inventario Actual 👁️')
  print(' 0. Salir 👋')
  print(36 * '-')
  opcion = int(input('\n >. Seleccione una opción: '))
  if opcion == 1: # Opción 1
      productos = input("Ingrese el nombre del producto a agregar: ").strip()
      if productos:
          sql = "INSERT INTO inventario (nombre) VALUES (%s)"
          valores = (productos,)
          # Ejecuta la instrucción SQL usando el valor ingresado por el usuario.
          cursor.execute(sql, valores)
          # Guarda definitivamente el cambio en la base de datos.
          conexion.commit()
          print(f"✅ Producto '{productos}' agregado al catálogo.\n")
      else:
          print("⚠ No puede agregar un producto vacío.\n")
  elif opcion == 2: # Opción 2
      productos = input("Ingrese el nombre del producto a eliminar: ").strip()
      # if libro in catalogo:
      # Prepara la instrucción SQL para eliminar el libro que coincida con el nombre.
      sql = "DELETE FROM inventario WHERE nombre = %s"
      valores = (productos,)
      # Ejecuta la instrucción para eliminar el libro.
      cursor.execute(sql, valores)
      # Guarda el cambio en la base de datos.
      conexion.commit()
      # Verifica si se eliminó al menos un registro.
      if cursor.rowcount > 0:
          print(f"🗑 Producto '{productos}' eliminado del catálogo.\n")
      else:
          print(f"⚠ El libro '{productos}' no se encuentra en el catálogo.\n")
  elif opcion == 3: # Opción 3
      # Ejecuta una consulta para obtener todos los libros registrados.
      cursor.execute("SELECT id, nombre FROM inventario")
      # Guarda todos los resultados obtenidos en la variable libros.
      productos = cursor.fetchall()
      # Verifica si no hay libros registrados.
      if len(productos) == 0:
          print("📖 El catálogo está vacío. No hay libros registrados.\n")
      else:
          print("\n⚙️ Catálogo de Productos:")
          # Recorre uno por uno los libros obtenidos de MySQL.
          for productos in productos:
              # Muestra el id y el nombre del libro.
              # libro[0] representa el ID.
              # libro[1] representa el nombre.
              print(f"{productos[0]}. {productos[1]}")
          print()
  elif opcion == 4: # Opción 4
    print(' >. Vuelva Hasta pronto🥺👋!!!')
    break
  else:
    print('Opción erronea, elija una opción correcta💢')
#Cierra el cursor.
cursor.close()
#Cierra la conexión con MySQL.
conexion.close()