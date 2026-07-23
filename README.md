# 🛒 Sistema de Gestión para Supermercado

Aplicación de consola en **Python puro** (sin librerías externas) para administrar el inventario de un pequeño supermercado, registrar ventas y generar reportes básicos. Los datos se guardan en archivos CSV, sin necesidad de instalar una base de datos.

## Funcionalidades

- **Inventario**: agregar, listar, buscar, actualizar stock y eliminar productos
- **Ventas**: registrar ventas con validación de stock disponible (no permite vender más de lo que hay)
- **Reportes**: ingresos totales, producto más vendido, productos con stock bajo
- **Persistencia**: toda la información se guarda automáticamente en `/data` como archivos `.csv`
- **Validaciones de negocio**: no se permiten precios o stock negativos, campos vacíos, ventas que excedan el stock, etc.

## Cómo ejecutarlo

No requiere instalar nada adicional, solo tener Python 3 instalado.

```bash
python3 main.py
```

Y navega el menú con los números que se muestran en pantalla.

## Estructura del proyecto

```
supermercado/
├── main.py                # Punto de entrada y menú principal
├── modules/
│   ├── inventario.py       # Alta, listado, búsqueda y edición de productos
│   ├── ventas.py           # Registro de ventas e historial
│   ├── reportes.py         # Cálculo de reportes (ingresos, stock bajo, etc.)
│   └── utils.py            # Lectura/escritura de CSV y validación de inputs
└── data/
    ├── productos.csv       # Inventario (se genera/actualiza automáticamente)
    └── ventas.csv           # Historial de ventas (se genera/actualiza automáticamente)
```

## Decisiones de diseño

- Se usó **CSV en vez de una base de datos** intencionalmente, para mantener el proyecto simple, portable y sin dependencias externas — cualquiera puede clonarlo y correrlo sin configurar nada.
- El código está separado en módulos por responsabilidad (inventario, ventas, reportes, utilidades) en vez de un solo archivo, para que sea más fácil de mantener y extender.

## Posibles mejoras futuras

- Migrar la persistencia de CSV a SQLite manteniendo la misma interfaz de funciones
- Agregar categorías de productos y filtros de búsqueda más avanzados
- Exportar reportes a un archivo (por ejemplo, PDF o Excel)

## Autor

Brandon Melinao Mardones
