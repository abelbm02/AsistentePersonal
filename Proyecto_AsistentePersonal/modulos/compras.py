"""Módulo 1: Gestión de compras (precios, descuentos, IVA y comparador por unidad)."""

from .validaciones import pedir_decimal, pedir_entero


def calcular_precio_final(
    precio_base: float,
    descuento_porcentaje: float = 0.0,
    iva_porcentaje: float = 21.0,
) -> tuple[float, float, float]:
    """Calcula el precio tras descuento, el precio final con IVA y el ahorro obtenido.

    Usa parámetros opcionales (descuento e IVA por defecto) y devuelve varios resultados.
    """
    if precio_base < 0:
        raise ValueError("El precio base no puede ser negativo.")
    if not (0 <= descuento_porcentaje <= 100):
        raise ValueError("El descuento debe estar entre 0 y 100.")
    if iva_porcentaje < 0:
        raise ValueError("El IVA no puede ser negativo.")

    ahorro = round(precio_base * (descuento_porcentaje / 100), 2)
    precio_con_descuento = round(precio_base - ahorro, 2)
    precio_final = round(precio_con_descuento * (1 + iva_porcentaje / 100), 2)
    return precio_con_descuento, precio_final, ahorro


def calcular_total_cesta(precios: list[float], iva_porcentaje: float = 21.0) -> tuple[float, float]:
    """Suma una lista de precios y devuelve el subtotal y el total con IVA."""
    if not precios:
        raise ValueError("La lista de precios no puede estar vacía.")
    if any(p < 0 for p in precios):
        raise ValueError("Los precios no pueden ser negativos.")
    if iva_porcentaje < 0:
        raise ValueError("El IVA no puede ser negativo.")

    subtotal = round(sum(precios), 2)
    total = round(subtotal * (1 + iva_porcentaje / 100), 2)
    return subtotal, total


def comparar_precio_unidad(
    precio_a: float,
    cantidad_a: float,
    precio_b: float,
    cantidad_b: float,
) -> tuple[float, float, str]:
    """Compara dos productos por su precio por unidad/kilo y devuelve cuál compensa más."""
    if precio_a < 0 or precio_b < 0:
        raise ValueError("Los precios no pueden ser negativos.")
    if cantidad_a <= 0 or cantidad_b <= 0:
        raise ValueError("Las cantidades deben ser mayores que cero.")

    unitario_a = round(precio_a / cantidad_a, 4)
    unitario_b = round(precio_b / cantidad_b, 4)

    if unitario_a < unitario_b:
        resultado = "La opción A es más económica por unidad."
    elif unitario_b < unitario_a:
        resultado = "La opción B es más económica por unidad."
    else:
        resultado = "Ambas opciones tienen el mismo precio por unidad."

    return unitario_a, unitario_b, resultado


def menu_compras() -> None:
    """Submenú interactivo para operaciones de gestión de compras."""
    while True:
        print("\n--- GESTIÓN DE COMPRAS ---")
        print("1. Calcular precio con descuento e IVA")
        print("2. Calcular total de una cesta de precios")
        print("3. Comparar precio por unidad / kilo")
        print("0. Volver al menú principal")

        opcion = pedir_entero("Elige una opción: ", minimo=0, maximo=3)
        if opcion == 0:
            break

        try:
            if opcion == 1:
                precio = pedir_decimal("Precio base (€): ", minimo=0)
                descuento = pedir_decimal("Descuento (%) [0-100]: ", minimo=0, maximo=100)
                iva = pedir_decimal("IVA (%) [ej. 21, 10, 4]: ", minimo=0)
                sin_iva, final, ahorro = calcular_precio_final(precio, descuento, iva)
                print(f"Ahorro por descuento: {ahorro:.2f} €")
                print(f"Precio tras descuento (sin IVA): {sin_iva:.2f} €")
                print(f"Precio final (con {iva:.1f}% IVA): {final:.2f} €")

            elif opcion == 2:
                cantidad = pedir_entero("¿Cuántos productos quieres sumar?: ", minimo=1)
                precios = [
                    pedir_decimal(f"Precio producto {i + 1} (€): ", minimo=0)
                    for i in range(cantidad)
                ]
                iva = pedir_decimal("IVA (%) [ej. 21]: ", minimo=0)
                subtotal, total = calcular_total_cesta(precios, iva)
                print(f"Subtotal (sin IVA): {subtotal:.2f} €")
                print(f"Total con IVA: {total:.2f} €")

            elif opcion == 3:
                pa = pedir_decimal("Precio opción A (€): ", minimo=0)
                ca = pedir_decimal("Cantidad/peso opción A: ", minimo=0, permitir_cero=False)
                pb = pedir_decimal("Precio opción B (€): ", minimo=0)
                cb = pedir_decimal("Cantidad/peso opción B: ", minimo=0, permitir_cero=False)
                ua, ub, mensaje = comparar_precio_unidad(pa, ca, pb, cb)
                print(f"Precio unitario A: {ua:.4f} € | Precio unitario B: {ub:.4f} €")
                print(mensaje)
        except ValueError as error:
            print(f"Error en el cálculo: {error}")
