import shutil

def centrar_texto(texto):
    ancho_terminal = shutil.get_terminal_size().columns
    texto_centrado = texto.center(ancho_terminal)
    print(texto_centrado)
    