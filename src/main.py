from readchar import readkey, key
import sys
from db import Tabla 
from root_options import Root
from menu import print_menu
from ventas import IniciarSesion

OPTIONS = ["Iniciar Sesion - Ventas" , "Usuario root", "Salir"]


def Iniciar_Sesion():
    vender = IniciarSesion()

def registro_root():
    root = Root()
    root.root()
    
ACCIONES = {
    "Iniciar Sesion - Ventas": Iniciar_Sesion,
    "Usuario root": registro_root,
    "Salir": None
} 

#Iniciamos con un menu interactivo que se mueve con las flechas del teclado
def main():
    Tabla()
    # Ocultar cursor
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

    current = 0
    print_menu(OPTIONS, current, titulo="Carnes Premium XO")
    try:
        while True:
            k = readkey()
            if k == key.UP:
                current = (current - 1) % len(OPTIONS)
            elif k == key.DOWN:
                current = (current + 1) % len(OPTIONS)
            elif k == key.ENTER:
                chosen = OPTIONS[current]
                print(f"\nSeleccionaste: {chosen}")

                if chosen == "Salir":
                    break

                ACCIONES[chosen]() 
            elif k.lower() == 'q':
                break
            print_menu(OPTIONS, current, titulo="Carnes Premium XO")
    
    finally:
        # Mostrar cursor al salir (importante)
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
