import os
import sys
from db import Database, Productos
from readchar import readkey, key
from menu import print_menu
from utils import centrar_texto
from datetime import datetime


"""Agregar despues el apartado para modificar precios"""

database = Database()  # Instancia de clase


def Registrar_empleado():
    os.system("clear")
    centrar_texto("Regristro de nuevo trabajador")
    # Mostrar el cursor
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

    # Pedir datos para registrar el empleado
    nombre_empleado = input("Ingresa el nombre del nuevo empleado => ")
    contrasena_empleado = input("Ingresa la contrasena del nuevo empleado => ")
    r = database.agregar_usuario(nombre_empleado, contrasena_empleado)
    if r:
        print(f"Empleado {nombre_empleado} registrado con exito")
    else:
        print("Error al registrar el empleado, el nombre de usuario ya existe")
    input("\nPresiona ENTER para volver al menú...")


def ListaEmpleados():
    os.system("clear")
    fecha = datetime.now()
    centrar_texto(
        f"Listado de empleados trabajando a fecha {fecha.strftime('%d/%m/%Y')}"
    )
    database.listar_usuarios()
    input("\nPresiona ENTER para volver al menu...")


def Eliminar_empleado():
    os.system("clear")
    centrar_texto("Selecciona el id del empleado que quieres eliminar")
    database.listar_usuarios()
    eliminar = int(input("\n=> "))
    database.eliminar_empleado(eliminar)

    input("\nPresiona ENTER para volver al menu...")


##    ----------------------- ESTA PARTE DE CODIGO SOLO REFERENCIA A LOS PRODUCTOS -------------------------- ####
def Ver_productos():
    os.system("clear")
    productos = Productos()
    productos.Listar_productos()

    input("\nPresiona ENTER para volver al menu...")


def Agregar_productos():
    os.system("clear")
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

    # Instancia de clase productos
    productos = Productos()
    error = 0
    centrar_texto("Agregar producto")

    while error < 3:
        # Convertir este valor a numeros
        codigo_producto = input(
            "Ingresa el codigo del nuevo producto (SOLO 4 caracteres) =>"
        )
        codigo_producto.strip()  # Elimina espacios en blanco

        # Los codigos no pueden tener mas de 4 numeros
        if len(codigo_producto) != 4:
            print("Tiene que tener 4 caracteres solamente")
            print("Vuelve a intentarlo por favor...\n")
            error += 1
        else:
            codigo_int = int(codigo_producto)
            nombre_producto = input("Ingresa el nombre del producto => ")
            stock_producto = int(input("Agrega el stock con el que cuentas => "))
            precio_kg = int(input("Agrega el precio por kg => "))
            productos.Agregar_productos(
                codigo_int, nombre_producto, stock_producto, precio_kg
            )
    input("\nPresiona ENTER para volver al menu...")


def Eliminar_productos():
    os.system("clear")
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

    print("Estos son los productos que se encuentran ahorita en stock")
    productos = Productos()
    productos.Listar_productos()

    producto_eliminarStr = input(
        "Ingresa el CODIGO del producto que deseas eliminar => "
    )
    producto_eliminarStr.strip()
    try:
        productos_eliminarInt = int(producto_eliminarStr)
        productos.Eliminar_producto(productos_eliminarInt)
    except ValueError as e:
        print(f"Ingresaste texto, favor de solo ingresar conteo_productos {e}")
    input("\nPresiona ENTER para volver al menu principal")


ACCIONES_ROOT = {
    "Registrar empleado": Registrar_empleado,
    "Lista de empleados": ListaEmpleados,
    "Eliminar empleado": Eliminar_empleado,
    "Ver productos": Ver_productos,
    "Agregar productos": Agregar_productos,
    "Eliminar producto": Eliminar_productos,
    # "Modificar precios": Modificar_precios,
    "Salir": None,
}
OPCIONES_ROOT = [
    "Registrar empleado",
    "Lista de empleados",
    "Eliminar empleado",
    "Ver productos",
    "Agregar productos",
    "Eliminar producto",
    "Salir",
]


class Root:
    def menu_root(self):
        # Ocultar el cursor
        sys.stdout.write("\033[?25l")
        sys.stdout.flush()

        self.current = 0
        print_menu(OPCIONES_ROOT, self.current, titulo="Menú ROOT")
        try:
            while True:
                k = readkey()
                if k == key.UP:
                    self.current = (self.current - 1) % len(OPCIONES_ROOT)
                elif k == key.DOWN:
                    self.current = (self.current + 1) % len(OPCIONES_ROOT)
                elif k == key.ENTER:
                    choice = OPCIONES_ROOT[self.current]

                    if choice == "Salir":
                        break

                    ACCIONES_ROOT[choice]()
                elif k.lower() == "q":
                    break
                print_menu(OPCIONES_ROOT, self.current, titulo="Menu ROOT")
        finally:
            # Mostrar cursor
            sys.stdout.write("\033[?25h")
            sys.stdout.flush()

    def root(self):
        os.system("clear")
        # Mostrar cursor
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()
        print("=== REGISTRO DE USUARIO ROOT ===")
        usuario = input("Ingresa el usuario => ")
        contrasena = input("Ingresa la contrasena => ")
        database = Database()  # Instancia de clase
        r = database.verificar_usuario(usuario, contrasena)
        if r:
            print(f"Bienvenido {usuario}")
            self.menu_root()
        else:
            print("Usuario o contrasena incorrectos")
        input("\nPresiona ENTER para volver al menú...")
