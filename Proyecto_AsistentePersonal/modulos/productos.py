"""Módulo 5: Gestión de productos (despensa, suplementos, stock y alertas)."""

from .almacenamiento import cargar_datos, guardar_datos
from .validaciones import pedir_entero, pedir_texto

ARCHIVO_PRODUCTOS = "productos.json"


def crear_producto(
    nombre: str,
    stock: int,
    categoria: str = "General",
    stock_minimo: int = 2,
    **atributos_extra: str | float,
) -> dict:
    """Crea un diccionario de producto admitiendo atributos dinámicos mediante **kwargs."""
    nombre_limpio = nombre.strip()
    if not nombre_limpio:
        raise ValueError("El nombre del producto no puede estar vacío.")
    if stock < 0:
        raise ValueError("El stock inicial no puede ser negativo.")
    if stock_minimo < 0:
        raise ValueError("El stock mínimo no puede ser negativo.")

    producto: dict = {
        "nombre": nombre_limpio,
        "categoria": categoria.strip() or "General",
        "stock": stock,
        "stock_minimo": stock_minimo,
    }
    for clave, valor in atributos_extra.items():
        if valor != "" and valor is not None:
            producto[clave] = valor
    return producto


def registrar_producto(
    productos: list[dict],
    nombre: str,
    stock: int,
    categoria: str = "General",
    stock_minimo: int = 2,
    **atributos_extra: str | float,
) -> dict:
    """Registra un producto nuevo en la lista evitando nombres duplicados."""
    if any(p["nombre"].lower() == nombre.strip().lower() for p in productos):
        raise ValueError(f"El producto '{nombre.strip()}' ya está registrado.")

    producto = crear_producto(nombre, stock, categoria, stock_minimo, **atributos_extra)
    productos.append(producto)
    return producto


def buscar_productos(productos: list[dict], consulta: str) -> list[dict]:
    """Busca productos por nombre o categoría usando una función lambda."""
    texto = consulta.strip().lower()
    if not texto:
        return []
    return list(
        filter(
            lambda p: texto in p["nombre"].lower() or texto in p.get("categoria", "").lower(),
            productos,
        )
    )


def actualizar_stock(productos: list[dict], nombre: str, variacion: int) -> int:
    """Suma o resta unidades al stock de un producto evitando valores negativos."""
    objetivo = nombre.strip().lower()
    for producto in productos:
        if producto["nombre"].lower() == objetivo:
            nuevo_stock = producto["stock"] + variacion
            if nuevo_stock < 0:
                raise ValueError(
                    f"Stock insuficiente: '{producto['nombre']}' tiene {producto['stock']} unidades."
                )
            producto["stock"] = nuevo_stock
            return nuevo_stock
    raise ValueError(f"No existe el producto '{nombre.strip()}'.")


def productos_stock_bajo(productos: list[dict]) -> list[dict]:
    """Devuelve los productos con existencias iguales o inferiores a su stock mínimo."""
    bajos = list(filter(lambda p: p["stock"] <= p.get("stock_minimo", 2), productos))
    return sorted(bajos, key=lambda p: p["stock"])


def _mostrar_productos(lista: list[dict]) -> None:
    """Muestra en consola los productos y sus existencias."""
    if not lista:
        print("No hay productos registrados.")
        return
    for idx, p in enumerate(lista, start=1):
        alerta = " [STOCK BAJO]" if p["stock"] <= p.get("stock_minimo", 2) else ""
        extras = {
            k: v for k, v in p.items() if k not in ("nombre", "categoria", "stock", "stock_minimo")
        }
        extra_txt = f" | Extra: {extras}" if extras else ""
        print(
            f"  {idx}. {p['nombre']} ({p.get('categoria', 'General')}) "
            f"- Stock: {p['stock']} (mín: {p.get('stock_minimo', 2)}){alerta}{extra_txt}"
        )


def menu_productos() -> None:
    """Submenú interactivo para gestión de inventario y alertas de existencias."""
    productos: list[dict] = cargar_datos(ARCHIVO_PRODUCTOS, [])
    if not isinstance(productos, list):
        productos = []

    while True:
        print(f"\n--- GESTIÓN DE PRODUCTOS ({len(productos)} registrados) ---")
        print("1. Registrar producto nuevo")
        print("2. Buscar productos (nombre o categoría)")
        print("3. Actualizar existencias (entrada / salida)")
        print("4. Ver todos los productos")
        print("5. Ver alertas de stock bajo")
        print("0. Volver al menú principal")

        opcion = pedir_entero("Elige una opción: ", minimo=0, maximo=5)
        if opcion == 0:
            break

        try:
            if opcion == 1:
                nombre = pedir_texto("Nombre del producto: ")
                categoria = pedir_texto("Categoría (despensa, suplementos, material) [General]: ", permitir_vacio=True)
                stock = pedir_entero("Stock inicial: ", minimo=0)
                stock_minimo = pedir_entero("Stock mínimo para aviso [ej. 2]: ", minimo=0)
                marca = pedir_texto("Marca (opcional): ", permitir_vacio=True)
                nuevo = registrar_producto(
                    productos,
                    nombre,
                    stock,
                    categoria or "General",
                    stock_minimo,
                    marca=marca,
                )
                guardar_datos(ARCHIVO_PRODUCTOS, productos)
                print(f"Producto '{nuevo['nombre']}' registrado.")

            elif opcion == 2:
                consulta = pedir_texto("Texto a buscar: ")
                resultados = buscar_productos(productos, consulta)
                print(f"\nResultados ({len(resultados)}):")
                _mostrar_productos(resultados)

            elif opcion == 3:
                nombre = pedir_texto("Nombre exacto del producto: ")
                variacion = pedir_entero("Variación de stock (+ para añadir, - para restar): ")
                nuevo_stock = actualizar_stock(productos, nombre, variacion)
                guardar_datos(ARCHIVO_PRODUCTOS, productos)
                print(f"Stock actualizado de '{nombre}': {nuevo_stock} unidades.")

            elif opcion == 4:
                print("\nInventario completo:")
                _mostrar_productos(sorted(productos, key=lambda p: p["nombre"].lower()))

            elif opcion == 5:
                bajos = productos_stock_bajo(productos)
                print(f"\nProductos con existencias bajas ({len(bajos)}):")
                _mostrar_productos(bajos)
        except ValueError as error:
            print(f"Error en inventario: {error}")
