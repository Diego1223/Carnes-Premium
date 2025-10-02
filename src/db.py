import mysql.connector
from mysql.connector import Error

CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "tuclave",
    "database": "carnes",
    "auth_plugin": "mysql_native_password"
}

#Despues crear otra tabla con productos
class Tabla:
    def __init__(self):
        try:
            #A contrasena se le agrego el UNIQUE mediante linea de comandos
            self.conexion = mysql.connector.connect(**CONFIG)
            self.cursor = self.conexion.cursor()
            self.query_tabla = """
            CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            contrasena VARCHAR(100) NOT NULL 
            )
            """

            #Tambien se creo mediante terminal esta tabla:
            #CREATE TABLE IF NOT EXISTS productos (
            #id_producto INT  PRIMARY KEY,
            #nombre_producto VARCHAR(100) NOT NULL,
            #stock FLOAT NOT NULL,
            #precio_kg FLOAT NOT NULL
            #);
            self.query_ventas = """
            CREATE TABLE IF NOT EXISTS ventas (
            id_venta INT AUTO_INCREMENT PRIMARY KEY,
            id_usuario INT NOT NULL,
            id_producto INT NOT NULL,
            cantidad_kg FLOAT NOT NULL,
            total FLOAT NOT NULL,
            fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id),
            FOREIGN KEY (id_producto) REFERENCES productos(id_producto)
            );
            """
            self.cursor.execute(self.query_tabla)
            self.conexion.commit()

            self.cursor.execute(self.query_ventas)
            self.conexion.commit()
        except Error as e:
            print(f"Error {e}")

class Database(Tabla):
    def __init__(self):
        super().__init__()
    
    def verificar_usuario(self, nombre, contrasena) -> bool:
        query_usuario = "SELECT id, nombre FROM usuarios WHERE nombre = %s AND contrasena = %s"
        parametros = (nombre, contrasena)

        self.cursor.execute(query_usuario, parametros)
        
        self.usuario = self.cursor.fetchone() #Regresa una tupla
        if self.usuario:
            self.user_id, self.nombre_usuario = self.usuario
            return True 
        else:
            return False
        
    def agregar_usuario(self, nombre, contrasena) -> bool:
        try:
            self.qry_nuevo_usuario = "INSERT INTO usuarios (nombre, contrasena) VALUES (%s, %s)"
            self.values = (nombre, contrasena)
            self.cursor.execute(self.qry_nuevo_usuario, self.values)
            self.conexion.commit()
            return True
        #Este bloque tambien trata las excepciones dadas por el UNIQUE (osea si intentamos)
        except Error as e:
            print(f"Error {e}")
            return False
    
    def listar_usuarios(self):
        try:
            #No muestra root porque es el superusuario
            #el WHERE nombre <> 'root' es como si pusieramos != 
            self.listar = "SELECT id, nombre FROM usuarios WHERE nombre <> 'root'"
            self.cursor.execute(self.listar)
            self.r = self.cursor.fetchall()

            self.conteo_usuarios = "SELECT COUNT(*) AS total FROM usuarios"
            self.cursor.execute(self.conteo_usuarios)
            fila = self.cursor.fetchone()
            print(f"Tienes {fila[0] - 1} empleados trabajando")

            for fila in self.r:
                print(f"Id: {fila[0]} | Nombre: {fila[1]}")
        except Error as e:
            print(f"Ocurrio un error {e}")

    def eliminar_empleado(self, id_eliminar):
        try:
            id_eliminar += 1
            self.qry_eliminar = "DELETE FROM usuarios WHERE id = %s"
            self.cursor.execute(self.qry_eliminar, (id_eliminar,))
            self.conexion.commit()

            if self.cursor:
                print("Se elimino el usuario con exito")
        except Error as e:
            print(f"Error {e}")
