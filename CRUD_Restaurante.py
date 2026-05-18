# Sistema de Gestión de un Restaurante
# DRCS
#Importa la librería que permite conectar Python con MySQL
import mysql.connector

# Conexión a MySQL
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="restaurante_db"
)

# Crea un cursor, que sirve para enviar instrucciones SQL desde Python hacia MySQL.
cursor = conexion.cursor()
while True:
 # Menú
 print('------------- Restaurante -----------------')
 print(' 1. Agregar Platillo ➕')
 print(' 2. Eliminar Platillo ➖')
 print(' 3. Visualizar menú Actual 👁️')
 print(' 0. Salir 👋')
 print(36 * '-')
 opcion = int(input('\n >. Seleccione una opción: '))
 if opcion == 1: # Opción 1
   platillo = input("Ingrese el nombre del Platillo a agregar: ").strip()
   if platillo:
        sql = "INSERT INTO menu (nombre) VALUES (%s)"
        valores = (platillo,)
        # Ejecuta la instrucción SQL usando el valor ingresado por el usuario.
        cursor.execute(sql, valores)
        # Guarda definitivamente el cambio en la base de datos.
        conexion.commit()
        print(f"✅ Platillo '{platillo}' agregado al catálogo.\n")
   else:
        print("⚠ No puede agregar un producto vacío.\n")
 elif opcion == 2: # Opción 2
      platillo = input("Ingrese el nombre del Platillo a eliminar: ").strip()
      # if libro in catalogo:
      # Prepara la instrucción SQL para eliminar el libro que coincida con el nombre.
      sql = "DELETE FROM inventario WHERE nombre = %s"
      valores = (platillo,)
      # Ejecuta la instrucción para eliminar el libro.
      cursor.execute(sql, valores)
      # Guarda el cambio en la base de datos.
      conexion.commit()
      # Verifica si se eliminó al menos un registro.
      if cursor.rowcount > 0:
          print(f"🗑 platillo '{platillo}' eliminado del catálogo.\n")
      else:
          print(f"⚠ El platillo '{platillo}' no se encuentra en el catálogo.\n")
 elif opcion == 3: # Opción 3
      # Ejecuta una consulta para obtener todos los libros registrados.
      cursor.execute("SELECT id, nombre FROM menu")
      # Guarda todos los resultados obtenidos en la variable libros.
      platillos = cursor.fetchall()
      # Verifica si no hay libros registrados.
      if len(platillos) == 0:
          print("📖 El menu está vacío. No hay platillos registrados.\n")
      else:
          print("\n🍽️ Menu de platillos:")
          # Recorre uno por uno los libros obtenidos de MySQL.
          for platillos in platillos:
              # Muestra el id y el nombre del libro.
              # libro[0] representa el ID.
              # libro[1] representa el nombre.
              print(f"{platillos[0]}. {platillos[1]}")
              print()
 elif opcion == 4: # Opción 4
   print(' >. Vuelva Hasta pronto🥺👋!!!')
   break
 else:
    print('❎ Opción erronea, elija una opción correcta💢')