"""
Gestión del inventario de productos: alta, listado, búsqueda,
actualización de stock y eliminación.
"""
from modules.utils import leer_csv, escribir_csv, pedir_numero, pedir_texto_no_vacio

ARCHIVO = "productos.csv"
COLUMNAS = ["id", "nombre", "precio", "stock"]


def cargar_productos():
    """Carga todos los productos desde el CSV, convirtiendo tipos numéricos."""
    filas = leer_csv(ARCHIVO, COLUMNAS)
    productos = []
    for fila in filas:
        productos.append({
            "id": int(fila["id"]),
            "nombre": fila["nombre"],
            "precio": float(fila["precio"]),
            "stock": int(fila["stock"]),
        })
    return productos


def guardar_productos(productos):
    """Persiste la lista completa de productos en el CSV."""
    escribir_csv(ARCHIVO, COLUMNAS, productos)


def siguiente_id(productos):
    """Calcula el próximo ID disponible (autoincremental simple)."""
    if not productos:
        return 1
    return max(p["id"] for p in productos) + 1


def buscar_por_id(productos, id_producto):
    """Devuelve el producto con el ID dado, o None si no existe."""
    for producto in productos:
        if producto["id"] == id_producto:
            return producto
    return None


def agregar_producto(productos):
    """Flujo interactivo para agregar un nuevo producto al inventario."""
    print("\n--- Agregar producto ---")
    nombre = pedir_texto_no_vacio("Nombre del producto: ")
    precio = pedir_numero("Precio ($): ", tipo=float, minimo=0)
    stock = pedir_numero("Stock inicial: ", tipo=int, minimo=0)

    nuevo_producto = {
        "id": siguiente_id(productos),
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
    }
    productos.append(nuevo_producto)
    guardar_productos(productos)
    print(f"✔ Producto '{nombre}' agregado con ID {nuevo_producto['id']}.")


def listar_productos(productos):
    """Muestra todos los productos en una tabla simple por consola."""
    print("\n--- Listado de productos ---")
    if not productos:
        print("No hay productos registrados todavía.")
        return

    print(f"{'ID':<5}{'Nombre':<25}{'Precio':<12}{'Stock':<8}")
    print("-" * 50)
    for p in productos:
        print(f"{p['id']:<5}{p['nombre']:<25}${p['precio']:<11.0f}{p['stock']:<8}")


def buscar_producto(productos):
    """Flujo interactivo de búsqueda de un producto por nombre (parcial)."""
    print("\n--- Buscar producto ---")
    termino = pedir_texto_no_vacio("Nombre (o parte del nombre) a buscar: ").lower()
    encontrados = [p for p in productos if termino in p["nombre"].lower()]

    if not encontrados:
        print("No se encontraron productos que coincidan.")
        return

    listar_productos(encontrados)


def actualizar_stock(productos):
    """Flujo interactivo para sumar o restar stock de un producto existente."""
    print("\n--- Actualizar stock ---")
    if not productos:
        print("No hay productos registrados todavía.")
        return

    listar_productos(productos)
    id_producto = int(pedir_numero("\nID del producto a actualizar: ", tipo=int, minimo=1))
    producto = buscar_por_id(productos, id_producto)

    if producto is None:
        print("⚠ No existe un producto con ese ID.")
        return

    print(f"Stock actual de '{producto['nombre']}': {producto['stock']}")
    nuevo_stock = pedir_numero("Nuevo stock: ", tipo=int, minimo=0)
    producto["stock"] = nuevo_stock
    guardar_productos(productos)
    print("✔ Stock actualizado correctamente.")


def eliminar_producto(productos):
    """Flujo interactivo para eliminar un producto del inventario."""
    print("\n--- Eliminar producto ---")
    if not productos:
        print("No hay productos registrados todavía.")
        return

    listar_productos(productos)
    id_producto = int(pedir_numero("\nID del producto a eliminar: ", tipo=int, minimo=1))
    producto = buscar_por_id(productos, id_producto)

    if producto is None:
        print("⚠ No existe un producto con ese ID.")
        return

    confirmacion = input(f"¿Confirmas eliminar '{producto['nombre']}'? (s/n): ").strip().lower()
    if confirmacion == "s":
        productos.remove(producto)
        guardar_productos(productos)
        print("✔ Producto eliminado.")
    else:
        print("Operación cancelada.")
