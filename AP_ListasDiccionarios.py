"""
AP_ListasDiccionarios.py
Funciones que trabajan con listas y diccionarios (agenda, inventario y análisis de entrenos).
"""

from Proyecto_AsistentePersonal.funciones import (
    actualizar_stock,
    agregar_contacto,
    buscar_contactos,
    buscar_productos,
    calcular_estadisticas,
    eliminar_contacto,
    ordenar_contactos,
    productos_stock_bajo,
    registrar_entreno,
    registrar_producto,
)


def main() -> None:
    """Programa de prueba para listas y diccionarios."""
    print("=== PRUEBA DE LISTAS Y DICCIONARIOS ===\n")

    # 1. Agenda de contactos (lista de diccionarios)
    agenda: list[dict] = []
    agregar_contacto(agenda, "Lucía Gómez", "611222333", "entreno", "lucia@mail.com")
    agregar_contacto(agenda, "Alberto Pérez", "622333444", "trabajo")
    agregar_contacto(agenda, "Marta Ruiz", "633444555", "entreno")

    print("Contactos ordenados alfabéticamente:")
    for c in ordenar_contactos(agenda, "nombre"):
        print(f"  - {c['nombre']} ({c['etiqueta']}): {c['telefono']}")

    print(f"Búsqueda 'entreno': {[c['nombre'] for c in buscar_contactos(agenda, 'entreno')]}")
    eliminar_contacto(agenda, "Alberto Pérez")
    print(f"Tras eliminar a Alberto Pérez quedan {len(agenda)} contactos.\n")

    # 2. Gestión de productos (inventario en lista de diccionarios)
    inventario: list[dict] = []
    registrar_producto(inventario, "Avena", 4, "Despensa", 2)
    registrar_producto(inventario, "Creatina", 1, "Suplementos", 2, marca="HSN")
    registrar_producto(inventario, "Comba", 2, "Material", 1)

    print(f"Búsqueda 'despensa': {[p['nombre'] for p in buscar_productos(inventario, 'despensa')]}")
    print(f"Alertas stock bajo antes de reponer: {[p['nombre'] for p in productos_stock_bajo(inventario)]}")
    nuevo_stock = actualizar_stock(inventario, "Creatina", 3)
    print(f"Stock de Creatina tras reponer +3: {nuevo_stock}\n")

    # 3. Análisis de entrenamientos
    sesiones: list[dict] = []
    registrar_entreno(sesiones, "Carrera continua", 42, 380)
    registrar_entreno(sesiones, "Fuerza tren superior", 55, 310)
    registrar_entreno(sesiones, "Movilidad", 20, 80)

    duraciones = [s["duracion_min"] for s in sesiones]
    cantidad, total, media, minimo, maximo = calcular_estadisticas(duraciones)
    print(
        f"Estadísticas de entrenos -> sesiones={cantidad}, total={total} min, "
        f"media={media} min, min={minimo} min, max={maximo} min"
    )


if __name__ == "__main__":
    main()
