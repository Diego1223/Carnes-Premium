from utils import centrar_texto
from db import Database, Ventas
import os
import sys


class IniciarSesion:
    def __init__(self):
        # Instancia de la clase (Verificar si el usuario es correcto)
        db = Database()

        os.system("clear")
        # Mostrar cursor
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()

        centrar_texto("Bienvenido. Inicia sesion para empezar tu turno!")
        self.nombre = input("Ingresa tu nombre => ")
        self.contrasena = input("Ingresa tu contrasena => ")
        self.verificacion = db.verificar_usuario(self.nombre, self.contrasena)

        if self.verificacion:
            os.system("clear")
            print("Verificado")
            # Aqui solo pedire vendedor, codigo y cantidad
            while True:
                codigo = int(input("Ingresa el codigo del articulo =>"))
                ventas = Ventas()
                ventas.verificar_codigo(codigo)
                
        else:
            print("Usuario o contrasena incorrectos")

        input("Presiona ENTER para regresar al menu... ")
