"""
Sistema de Gestión para Supermercado
-------------------------------------
Aplicación de consola en Python puro para administrar inventario,
registrar ventas y generar reportes. Los datos se guardan en archivos
CSV dentro de la carpeta /data, sin dependencias externas.

Autor: Brandon Melinao Mardones
"""
from modules.inventario import (
    cargar_productos,
    agregar_producto,
    listar_productos,
    buscar_producto,
    actualizar_stock,
    eliminar_producto,
)
from modules.ventas import cargar_ventas, registrar_venta, historial_ventas
from modules.reportes import reporte_ventas, reporte_bajo_stock


def mostrar_menu():
    print("\n" + "=" * 40)
    print("   SISTEMA DE GESTIÓN - SUPERMERCADO")
    print("=" * 40)
    print("1. Agregar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("4. Actualizar stock")
    print("5. Eliminar producto")
    print("6. Registrar venta")
    print("7. Ver historial de ventas")
    print("8. Reporte de ventas")
    print("9. Reporte de stock bajo")
    print("0. Salir")
    print("=" * 40)


def main():
    productos = cargar_productos()
    ventas = cargar_ventas()

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            agregar_producto(productos)
        elif opcion == "2":
            listar_productos(productos)
        elif opcion == "3":
            buscar_producto(productos)
        elif opcion == "4":
            actualizar_stock(productos)
        elif opcion == "5":
            eliminar_producto(productos)
        elif opcion == "6":
            registrar_venta(productos, ventas)
        elif opcion == "7":
            historial_ventas(ventas)
        elif opcion == "8":
            reporte_ventas(ventas)
        elif opcion == "9":
            reporte_bajo_stock(productos)
        elif opcion == "0":
            print("\n¡Hasta luego!")
            break
        else:
            print("⚠ Opción inválida, intenta de nuevo.")


if __name__ == "__main__":
    main()
