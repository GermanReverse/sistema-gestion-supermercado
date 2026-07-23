"""
Reportes simples calculados a partir del historial de ventas:
ingresos totales, producto más vendido y productos con bajo stock.
"""


def reporte_ventas(ventas):
    """Muestra ingresos totales, unidades vendidas y el producto más vendido."""
    print("\n--- Reporte de ventas ---")
    if not ventas:
        print("Todavía no hay ventas registradas para generar un reporte.")
        return

    total_ingresos = sum(v["total"] for v in ventas)
    total_unidades = sum(v["cantidad"] for v in ventas)

    unidades_por_producto = {}
    for v in ventas:
        nombre = v["producto_nombre"]
        unidades_por_producto[nombre] = unidades_por_producto.get(nombre, 0) + v["cantidad"]

    producto_top = max(unidades_por_producto, key=unidades_por_producto.get)

    print(f"Ingresos totales:         ${total_ingresos:,.0f}")
    print(f"Unidades vendidas:        {total_unidades}")
    print(f"Producto más vendido:     {producto_top} "
          f"({unidades_por_producto[producto_top]} unidades)")


def reporte_bajo_stock(productos, umbral=5):
    """Lista los productos cuyo stock está por debajo del umbral indicado."""
    print(f"\n--- Productos con stock bajo (< {umbral}) ---")
    bajos = [p for p in productos if p["stock"] < umbral]

    if not bajos:
        print("No hay productos con stock bajo. Todo en orden.")
        return

    for p in bajos:
        print(f"  ⚠ {p['nombre']}: quedan {p['stock']} unidades")
