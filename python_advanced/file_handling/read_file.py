#!/usr/bin/env python3

"""Una funcion para leer archivos de texto en UTF-8"""


def read_file(filename=""):
    """Una funcion para leer archivos de texto con utf-8"""

    with open(filename, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()

    print(contenido, end="")
