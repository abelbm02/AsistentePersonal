"""Módulo 2: Gestión económica (presupuesto mensual, gastos y reparto de cuentas)."""

from .almacenamiento import cargar_datos, guardar_datos
from .validaciones import pedir_decimal, pedir_entero, pedir_lista_numeros, pedir_texto

ARCHIVO_ECONOMIA = "economia.json"


def sumar_gastos(*gastos: float) -> float:
    """Suma una cantidad variable de gastos usando *args."""
    if any(gasto < 0 for gasto in gastos):
        raise ValueError("Los gastos no pueden ser negativos.")
    return round(sum(gastos), 2)


def calcular_reparto_cuenta(
    total: float,
    personas: int,
    propina_porcentaje: float = 0.0,
) -> tuple[float, float, float]:
    """Reparte una cuenta entre varias personas con propina opcional.

    Devuelve (total_con_propina, por_persona, importe_propina).
    """
    if total < 0:
        raise ValueError("El total de la cuenta no puede ser negativo.")
    if personas <= 0:
        raise ValueError("El número de personas debe ser mayor que cero.")
    if propina_porcentaje < 0:
        raise ValueError("La propina no puede ser negativa.")

    importe_propina = round(total * (propina_porcentaje / 100), 2)
    total_con_propina = round(total + importe_propina, 2)
    por_persona = round(total_con_propina / personas, 2)
    return total_con_propina, por_persona, importe_propina


def analizar_presupuesto(presupuesto: float, gastos: list[float]) -> tuple[float, float, float]:
    """Calcula el gasto acumulado, el saldo restante y el porcentaje consumido."""
    if presupuesto <= 0:
        raise ValueError("El presupuesto debe ser mayor que cero.")

    total_gastado = sumar_gastos(*gastos)
    restante = round(presupuesto - total_gastado, 2)
    porcentaje = round((total_gastado / presupuesto) * 100, 2)
    return total_gastado, restante, porcentaje


def _cargar_estado_economia() -> dict:
    """Carga el diccionario de presupuesto y gastos desde JSON."""
    datos = cargar_datos(ARCHIVO_ECONOMIA, {"presupuesto": 0.0, "gastos": []})
    if not isinstance(datos, dict):
        return {"presupuesto": 0.0, "gastos": []}
    datos.setdefault("presupuesto", 0.0)
    datos.setdefault("gastos", [])
    return datos


def menu_economia() -> None:
    """Submenú interactivo para gestión económica y guardado de gastos."""
    estado = _cargar_estado_economia()

    while True:
        print("\n--- GESTIÓN ECONÓMICA ---")
        print(f"Presupuesto mensual actual: {estado['presupuesto']:.2f} €")
        print("1. Establecer o actualizar presupuesto mensual")
        print("2. Registrar un gasto")
        print("3. Sumar varios gastos rápidos (*args)")
        print("4. Ver resumen del presupuesto")
        print("5. Repartir cuenta entre amigos")
        print("0. Volver al menú principal")

        opcion = pedir_entero("Elige una opción: ", minimo=0, maximo=5)
        if opcion == 0:
            break

        try:
            if opcion == 1:
                nuevo_presupuesto = pedir_decimal("Presupuesto mensual (€): ", minimo=0, permitir_cero=False)
                estado["presupuesto"] = nuevo_presupuesto
                guardar_datos(ARCHIVO_ECONOMIA, estado)
                print("Presupuesto actualizado y guardado.")

            elif opcion == 2:
                concepto = pedir_texto("Concepto del gasto: ")
                importe = pedir_decimal("Importe (€): ", minimo=0, permitir_cero=False)
                estado["gastos"].append({"concepto": concepto, "importe": importe})
                guardar_datos(ARCHIVO_ECONOMIA, estado)
                print(f"Gasto '{concepto}' ({importe:.2f} €) guardado.")

            elif opcion == 3:
                cantidades = pedir_lista_numeros("Introduce los importes separados por espacios o comas: ", minimo=0)
                total = sumar_gastos(*cantidades)
                print(f"Suma total de los {len(cantidades)} gastos: {total:.2f} €")

            elif opcion == 4:
                if estado["presupuesto"] <= 0:
                    print("Primero debes establecer un presupuesto mensual (opción 1).")
                    continue
                importes = [float(item["importe"]) for item in estado["gastos"]]
                gastado, restante, porcentaje = analizar_presupuesto(estado["presupuesto"], importes)
                print(f"\nGastos registrados: {len(importes)}")
                for item in estado["gastos"]:
                    print(f"  - {item['concepto']}: {item['importe']:.2f} €")
                print(f"Total gastado: {gastado:.2f} € ({porcentaje:.1f}% del presupuesto)")
                if restante >= 0:
                    print(f"Saldo restante: {restante:.2f} €")
                else:
                    print(f"¡Has superado el presupuesto en {abs(restante):.2f} €!")

            elif opcion == 5:
                total = pedir_decimal("Total de la cuenta (€): ", minimo=0, permitir_cero=False)
                personas = pedir_entero("Número de personas: ", minimo=1)
                propina = pedir_decimal("Propina (%) [0 si no hay]: ", minimo=0)
                total_final, por_persona, importe_propina = calcular_reparto_cuenta(
                    total, personas, propina
                )
                print(f"Propina: {importe_propina:.2f} € | Total con propina: {total_final:.2f} €")
                print(f"Corresponde a cada persona: {por_persona:.2f} €")
        except ValueError as error:
            print(f"Error en la operación: {error}")
