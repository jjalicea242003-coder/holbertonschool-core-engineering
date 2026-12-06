#!/usr/bin/env python3

"""A function that writes a text file in utf-8"""


def write_file(filename="", text=""):
    """Receives a file, replace its previous content with a new one """
    with open(filename, "w", encoding="utf-8") as archivo:
        caracteres_escritos = archivo.write(text)
    return caracteres_escritos
