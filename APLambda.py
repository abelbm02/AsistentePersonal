"""
APLambda.py
Ejemplos de funciones lambda aplicadas a ordenación y filtrado de datos.
"""

from Proyecto_AsistentePersonal.funciones import (
    filtrar_entrenos_por_objetivo,
    filtrar_valores_mayores,
    ordenar_contactos,
    productos_stock_bajo,
)


def main() -> None:
    """Programa de prueba para funciones lambda."""
    print("=== PRUEBA DE FUNCIONES LAMBDA ===\n")

    # 1. Lambdas directas sobre listas numéricas (cálculo rápido, map y filter)
    aplicar_iva_21 = lambda precio: round(precio * 1.21, 2)
    es_aprobado = lambda nota: nota >= 5.0

    precios = [10.0, 25.5, 40.0]
    precios_con_iva = list(map(aplicar_iva_21, precios))
    print(f"Precios base: {precios} -> con 21% IVA (lambda + map): {precios_con_iva}")

    notas = [4.2, 5.0, 7.8, 3.9, 9.1]
    aprobados = list(filter(es_aprobado, notas))
    print(f"Notas: {notas} -> aprobados (lambda + filter): {aprobados}")

    # 2. Lambdas del proyecto: filtrar valores y entrenos por objetivo
    print(f"Valores >= 50: {filtrar_valores_mayores([20, 50, 65, 30, 90], 50)}")

    entrenos = [
        {"actividad": "Carrera", "duracion_min": 45, "calorias": 420},
        {"actividad": "Estiramientos", "duracion_min": 15, "calorias": 50},
        {"actividad": "Ciclismo", "duracion_min": 70, "calorias": 600},
    ]
    intensos = filtrar_entrenos_por_objetivo(entrenos, 40)
    print(f"Entrenos >= 40 min (ordenados de mayor a menor): {[e['actividad'] for e in intensos]}")

    # 3. Lambdas del proyecto: ordenar contactos y detectar stock bajo
    contactos = [
        {"nombre": "Zaira", "telefono": "600111222", "etiqueta": "trabajo"},
        {"nombre": "Ana", "telefono": "600333444", "etiqueta": "familia"},
        {"nombre": "Luis", "telefono": "600555666", "etiqueta": "entreno"},
    ]
    print(f"Contactos ordenados con lambda: {[c['nombre'] for c in ordenar_contactos(contactos)]}")

    productos = [
        {"nombre": "Magnesio", "stock": 0, "stock_minimo": 2},
        {"nombre": "Agua", "stock": 12, "stock_minimo": 4},
        {"nombre": "Barritas", "stock": 2, "stock_minimo": 3},
    ]
    print(f"Productos con stock bajo (lambda): {[p['nombre'] for p in productos_stock_bajo(productos)]}")


if __name__ == "__main__":
    main()
