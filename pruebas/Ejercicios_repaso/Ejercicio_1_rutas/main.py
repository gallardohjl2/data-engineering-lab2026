"""
Ejercicio1 - Path.cwd() y __file__

Objetivo:

Entender la diferencia entre Path.cwd() y __file__


"""

from pathlib import Path

print("Directorio Actual: ")
print(Path.cwd())

print("\nArchivo Actual: ")
print(__file__)

print("\nDirectorio del archivo")
print(Path(__file__).resolve().parent)
