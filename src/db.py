import mysql.connector
from mysql.connector import Error
from tabulate import tabulate


CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "tuclave",
    "database": "carnes",
    "auth_plugin": "mysql_native_password",
}


# Despues crear otra tabla con productos
class Tabla:
    def __init__(self):
        try:
            # A contrasena se le agrego el UNIQUE mediante linea de comandos
            self.conexion = mysql.connector.connect(**CONFIG)
            self.cursor = self.conexion.cursor()
            self.query_tabla = """
            CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            contrasena VARCHAR(100) NOT NULL 
            )
            """

            # Tambien se creo mediante terminal esta tabla:
            # CREATE TABLE IF NOT EXISTS productos (
            # id_producto INT  PRIMARY KEY,
            # nombre_producto VARCHAR(100) NOT NULL,
            # stock FLOAT NOT NULL,
            # precio_kg FLOAT NOT NULL
            # );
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


# MANEJO EXCLUSIVO DE TABLA EMPLEADOS
class Database(Tabla):
    def __init__(self):
        super().__init__()

    def verificar_usuario(self, nombre, contrasena) -> bool:
        query_usuario = (
            "SELECT id, nombre FROM usuarios WHERE nombre = %s AND contrasena = %s"
        )
        parametros = (nombre, contrasena)

        self.cursor.execute(query_usuario, parametros)

        self.usuario = self.cursor.fetchone()  # Regresa una tupla
        if self.usuario:
            self.user_id, self.nombre_usuario = self.usuario
            return True
        else:
            return False

    def agregar_usuario(self, nombre, contrasena) -> bool:
        try:
            self.qry_nuevo_usuario = (
                "INSERT INTO usuarios (nombre, contrasena) VALUES (%s, %s)"
            )
            self.values = (nombre, contrasena)
            self.cursor.execute(self.qry_nuevo_usuario, self.values)
            self.conexion.commit()
            return True
        # Este bloque tambien trata las excepciones dadas por el UNIQUE (osea si intentamos)
        except Error as e:
            print(f"Error {e}")
            return False

    def listar_usuarios(self):
        try:
            # No muestra root porque es el superusuario
            # el WHERE nombre <> 'root' es como si pusieramos !=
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


# MANEJO EXCLUSIVO DE TABLA PRODUCTOS
class Productos(Tabla):
    def __init__(self):
        # hereda de la clase tabla
        super().__init__()

    def Listar_productos(self):
        try:
            self.q_listar_productos = "SELECT * FROM productos"
            self.cursor.execute(self.q_listar_productos)
            r = self.cursor.fetchall()  # Recupera todos los datos

            # Productos en existencia
            self.conteo_productos = "SELECT COUNT(*) AS total FROM productos"
            self.cursor.execute(self.conteo_productos)
            r_conteo = self.cursor.fetchone()
            print(f"Cuentas con {r_conteo} productos")

            # Esta funcion tabulate nos hace un cuadro de los datos que recopilamos
            print(tabulate(r, headers="firstrow", tablefmt="grid"))

        except Exception as e:
            print(f"Ocurrio un error {e}")

    def Agregar_productos(self, codigo_producto, nombre_producto, stock, precio_kg):
        try:
            # Verificar si el id_producto ya esta referenciado con otro producto existente
            repetido = "SELECT COUNT(*) FROM productos WHERE id_producto = %s OR nombre_producto = %s"
            self.cursor.execute(repetido, (codigo_producto, nombre_producto))
            resultado = self.cursor.fetchone()[0]

            if resultado > 0:
                print("Ya esta registrado algun elemento de la base de datos")

            else:
                query = "INSERT INTO productos VALUES(%s, %s, %s, %s)"
                valores = (codigo_producto, nombre_producto, stock, precio_kg)
                self.cursor.execute(query, valores)
                self.conexion.commit()

                if self.cursor:
                    print("Producto agregado con exito")
                else:
                    print("Ocurrio un problema, no se pudo agregar correctamente!")

        except Exception as e:
            print(f"Ocurrio un error {e}")

    # Seguir con esta conexion!
    def Eliminar_producto(self, codigo):
        try:
            query = "DELETE FROM productos WHERE id_producto = %s"
            parametros = (codigo,)

            self.cursor.execute(query, parametros)
            self.conexion.commit()
            if self.cursor:
                print("Elemento eliminado con exito")
        except Exception as e:
            print(f"Ocurrio un eror {e}")


# Aqui registrare el id_venta, total y fecha


class Ventas(Tabla):
    def __init__(self):
        super().__init__()  # HERENCIA DE LA CLASE TABLA

    # def Venta(self, vendedor, codigo, cantidad):        

    def verificar_codigo(self, codigo) -> bool:
        try:
            query = "SELECT * FROM productos WHERE id_producto = %s"
            parametro = (codigo,)
            self.cursor.execute(query, parametro)
            self.info_producto = self.cursor.fetchone()

            if self.info_producto:
                #Informacion importante sobre la venta que realizaremos
                self.id_producto, self.nombre_producto, self.stock, self.precio_kg = self.info_producto
                cantidad = float(input("Cantidad -> "))
                if cantidad <= self.stock:
                    costo = (cantidad * self.precio_kg) / 1
                    print(f"Se cobrara un total de {costo}")
                    
                    confirmar_venta = input("ingresa y para continuar o pulsa enter para continuar")
                    if confirmar_venta == 'y':
                        #Registrar la venta
                        print("Generando ticket") 
                    else:
                        print("Ok")
                else:
                    print("No hacer la venta")
                return True
            else:
                print("No se encontro el producto")

        except Exception as e:
            print(f"Error {e}")
