#!/usr/bin/env python3

"""A function that appends a text into a text file"""


def append_write(filename="", text=""):
    """Appends a text"""
    with open(filename, "a", encoding="utf-8") as archivo:
        append = archivo.write(text)

        return append
