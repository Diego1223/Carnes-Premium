
def print_menu(options, current, titulo="Menu"):
    print("\033c", end="")  # limpia la terminal
    print(f"{titulo} - Elige una opcion")
    for i, opt in enumerate(options):
        prefix = "→ " if i == current else "  "
        print(f"{prefix}{opt}")

    