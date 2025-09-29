from utils import centrar_texto
from db import Database
import os
import sys

class IniciarSesion:
    def __init__(self):
        #Instancia de la clase (Verificar si el usuario es correcto)
        db = Database()
        
        os.system("clear")
        #Mostrar cursor
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()


        centrar_texto("Bienvenido. Inicia sesion para empezar tu turno!")
        self.nombre = input("Ingresa tu nombre => ")
        self.contrasena = input("Ingresa tu contrasena => ")
        self.verificacion = db.verificar_usuario(self.nombre, self.contrasena)

        if self.verificacion:
            print("Verificado")
        else:
            print("Usuario o contrasena incorrectos")

        input("Presiona ENTER para regresar al menu... ")


#LABOR DE VENTA 
### ----- PROGRAMAR TODO LO QUE TIENE QUE VER CON LAS VENTAS