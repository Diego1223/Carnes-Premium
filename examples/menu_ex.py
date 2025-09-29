from readchar import readkey, key
import sys

OPTIONS = ["Nueva tarea", "Listar tareas", "Borrar tarea", "Salir"]

def print_menu(current):
    print("\033c", end="")  # limpia la terminal
    print("Menú interactivo — usa flechas y Enter (q para salir)\n")
    for i, opt in enumerate(OPTIONS):
        prefix = "→ " if i == current else "  "
        print(f"{prefix}{opt}")

def main():
    # Ocultar cursor
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

    current = 0
    print_menu(current)
    try:
        while True:
            k = readkey()
            if k == key.UP:
                current = (current - 1) % len(OPTIONS)
                print_menu(current)
            elif k == key.DOWN:
                current = (current + 1) % len(OPTIONS)
                print_menu(current)
            elif k == key.ENTER:
                chosen = OPTIONS[current]
                print(f"\nSeleccionaste: {chosen}")
                if chosen == "Salir":
                    break
                input("Presiona Enter para volver al menú...")
                print_menu(current)
            elif k.lower() == 'q':
                break
    finally:
        # Mostrar cursor al salir (importante)
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
