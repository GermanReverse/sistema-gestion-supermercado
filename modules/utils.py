"""
Funciones utilitarias compartidas: lectura/escritura de archivos CSV
y validación de datos ingresados por el usuario.
"""
import csv
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def ruta_archivo(nombre_archivo):
    """Devuelve la ruta absoluta de un archivo dentro de /data."""
    return os.path.join(DATA_DIR, nombre_archivo)


def leer_csv(nombre_archivo, columnas):
    """
    Lee un archivo CSV y devuelve una lista de diccionarios.
    Si el archivo no existe, lo crea vacío con el encabezado dado.
    """
    ruta = ruta_archivo(nombre_archivo)

    if not os.path.exists(ruta):
        with open(ruta, mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(columnas)
        return []

    with open(ruta, mode="r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        return list(lector)


def escribir_csv(nombre_archivo, columnas, filas):
    """Sobreescribe un archivo CSV completo con la lista de filas dada."""
    ruta = ruta_archivo(nombre_archivo)
    with open(ruta, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)


def pedir_numero(mensaje, tipo=float, minimo=None):
    """
    Solicita un número al usuario, validando el tipo y un mínimo opcional.
    Repite la pregunta hasta recibir un valor válido.
    """
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = tipo(entrada)
        except ValueError:
            print(f"  ⚠ Ingresa un número válido.")
            continue

        if minimo is not None and valor < minimo:
            print(f"  ⚠ El valor debe ser mayor o igual a {minimo}.")
            continue

        return valor


def pedir_texto_no_vacio(mensaje):
    """Solicita un texto al usuario, sin permitir que quede vacío."""
    while True:
        entrada = input(mensaje).strip()
        if entrada:
            return entrada
        print("  ⚠ Este campo no puede estar vacío.")
