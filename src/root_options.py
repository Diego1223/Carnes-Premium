import os
import sys
from db import Database
from readchar import readkey, key
from menu import print_menu
from utils import centrar_texto
from datetime import datetime


database = Database() #Instancia de clase

def Registrar_empleado():
    os.system("clear")
    centrar_texto("Regristro de nuevo trabajador")
    #Mostrar el cursor
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()
    
    #Pedir datos para registrar el empleado 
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
    centrar_texto(f"Listado de empleados trabajando a fecha {fecha.strftime('%d/%m/%Y')}")
    database.listar_usuarios()
    input("\nPresiona ENTER para volver al menu...")

def Eliminar_empleado():
    os.system("clear")
    centrar_texto("Selecciona el id del empleado que quieres eliminar")
    database.listar_usuarios()
    eliminar = int(input("\n=> "))
    database.eliminar_empleado(eliminar)
    
    input("\nPresiona ENTER para volver al menu...")

#Esto se quedara para despues
#Listar los productos por categorias
def Ver_productos():
    pass

def Agregar_productos():
    pass

def Modificar_precios():
    pass

ACCIONES_ROOT = {"Registrar empleado": Registrar_empleado,
                "Lista de empleados": ListaEmpleados, 
                "Eliminar empleado": Eliminar_empleado,
                "Ver productos": Ver_productos, 
                "Agregar productos": Agregar_productos, 
                "Modificar precios": Modificar_precios,
                "Salir": None}

OPCIONES_ROOT = ["Registrar empleado", "Lista de empleados","Eliminar empleado", "Ver productos", "Agregar productos", "Modificar precios", "Salir"]



class Root:
    def menu_root(self):
        #Ocultar el cursor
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
                elif k.lower() == 'q':
                    break
                print_menu(OPCIONES_ROOT, self.current, titulo="Menu ROOT")
        finally:
            #Mostrar cursor
            sys.stdout.write("\033[?25h")
            sys.stdout.flush()

    def root(self):
        os.system("clear")
        #Mostrar cursor
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()
        print("=== REGISTRO DE USUARIO ROOT ===") 
        usuario = input("Ingresa el usuario => ")
        contrasena = input("Ingresa la contrasena => ")
        database = Database() #Instancia de clase
        r = database.verificar_usuario(usuario, contrasena)
        if r:
            print(f"Bienvenido {usuario}")
            self.menu_root()
        else:
            print("Usuario o contrasena incorrectos")
        input("\nPresiona ENTER para volver al menú...")
    