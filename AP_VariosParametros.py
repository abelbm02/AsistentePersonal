"""
AP_VariosParametros.py
Funciones con varios parámetros, parámetros opcionales, *args, **kwargs y retorno múltiple.
"""

from Proyecto_AsistentePersonal.funciones import (
    analizar_presupuesto,
    calcular_precio_final,
    calcular_reparto_cuenta,
    comparar_precio_unidad,
    convertir_temperatura,
    crear_producto,
    sumar_gastos,
)


def main() -> None:
    """Programa de prueba para funciones con varios parámetros, opcionales, *args y **kwargs."""
    print("=== PRUEBA DE FUNCIONES CON VARIOS PARÁMETROS ===\n")

    # 1. Parámetros opcionales + retorno múltiple
    sin_iva, final_defecto, ahorro = calcular_precio_final(100)
    print(f"Compra 100 € (valores por defecto: 0% dto, 21% IVA) -> final={final_defecto} €, ahorro={ahorro} €")

    sin_iva2, final_dto, ahorro2 = calcular_precio_final(100, descuento_porcentaje=15, iva_porcentaje=10)
    print(f"Compra 100 € (15% dto, 10% IVA) -> sin IVA={sin_iva2} €, final={final_dto} €, ahorro={ahorro2} €")

    # 2. Varios parámetros (comparador y conversor general)
    ua, ub, veredicto = comparar_precio_unidad(4.5, 1.5, 5.2, 2.0)
    print(f"Comparador -> Opción A: {ua} €/u | Opción B: {ub} €/u -> {veredicto}")
    print(f"Conversor general -> 300 K a °C = {convertir_temperatura(300, 'K', 'C')} °C")

    # 3. *args (número variable de gastos)
    total_gastos = sumar_gastos(12.50, 34.20, 8.30, 15.00)
    print(f"Suma con *args (4 gastos) -> {total_gastos} €")
    gastado, restante, pct = analizar_presupuesto(500, [120, 80.5, 49.5])
    print(f"Presupuesto 500 € -> gastado={gastado} €, restante={restante} € ({pct}%)")

    # 4. Reparto de cuenta con parámetro opcional de propina
    total_prop, por_persona, propina = calcular_reparto_cuenta(80, 4, propina_porcentaje=10)
    print(f"Cuenta 80 € entre 4 (10% propina) -> propina={propina} €, total={total_prop} €, c/u={por_persona} €")

    # 5. **kwargs (atributos dinámicos en producto)
    producto = crear_producto("Proteína Whey", 3, "Suplementos", 1, marca="ON", peso_kg=2.0, sabor="Chocolate")
    print(f"Producto creado con **kwargs -> {producto}")


if __name__ == "__main__":
    main()
