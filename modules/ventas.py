"""
Registro y consulta de ventas. Cada venta descuenta stock del
producto correspondiente y valida que haya suficiente disponible.
"""
from datetime import datetime
from modules.utils import leer_csv, escribir_csv, pedir_numero
from modules.inventario import buscar_por_id, guardar_productos, listar_productos

ARCHIVO = "ventas.csv"
COLUMNAS = ["id", "producto_id", "producto_nombre", "cantidad", "total", "fecha"]


def cargar_ventas():
    """Carga todas las ventas desde el CSV, convirtiendo tipos numéricos."""
    filas = leer_csv(ARCHIVO, COLUMNAS)
    ventas = []
    for fila in filas:
        ventas.append({
            "id": int(fila["id"]),
            "producto_id": int(fila["producto_id"]),
            "producto_nombre": fila["producto_nombre"],
            "cantidad": int(fila["cantidad"]),
            "total": float(fila["total"]),
            "fecha": fila["fecha"],
        })
    return ventas


def guardar_ventas(ventas):
    """Persiste la lista completa de ventas en el CSV."""
    escribir_csv(ARCHIVO, COLUMNAS, ventas)


def siguiente_id(ventas):
    """Calcula el próximo ID disponible para una venta."""
    if not ventas:
        return 1
    return max(v["id"] for v in ventas) + 1


def registrar_venta(productos, ventas):
    """
    Flujo interactivo para registrar una venta: valida que el producto
    exista y que haya stock suficiente antes de descontarlo.
    """
    print("\n--- Registrar venta ---")
    if not productos:
        print("No hay productos registrados todavía.")
        return

    listar_productos(productos)
    id_producto = int(pedir_numero("\nID del producto a vender: ", tipo=int, minimo=1))
    producto = buscar_por_id(productos, id_producto)

    if producto is None:
        print("⚠ No existe un producto con ese ID.")
        return

    cantidad = pedir_numero(f"Cantidad a vender (stock disponible: {producto['stock']}): ",
                             tipo=int, minimo=1)

    if cantidad > producto["stock"]:
        print(f"⚠ Stock insuficiente. Solo quedan {producto['stock']} unidades.")
        return

    total = round(cantidad * producto["precio"], 0)

    nueva_venta = {
        "id": siguiente_id(ventas),
        "producto_id": producto["id"],
        "producto_nombre": producto["nombre"],
        "cantidad": cantidad,
        "total": total,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    producto["stock"] -= cantidad
    ventas.append(nueva_venta)

    guardar_productos(productos)
    guardar_ventas(ventas)

    print(f"✔ Venta registrada: {cantidad} x {producto['nombre']} = ${total:.0f}")


def historial_ventas(ventas):
    """Muestra todas las ventas registradas en una tabla simple."""
    print("\n--- Historial de ventas ---")
    if not ventas:
        print("Todavía no se han registrado ventas.")
        return

    print(f"{'ID':<5}{'Producto':<25}{'Cant.':<8}{'Total':<12}{'Fecha':<18}")
    print("-" * 68)
    for v in ventas:
        print(f"{v['id']:<5}{v['producto_nombre']:<25}{v['cantidad']:<8}"
              f"${v['total']:<11.0f}{v['fecha']:<18}")
