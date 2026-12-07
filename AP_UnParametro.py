"""
AP_UnParametro.py
Funciones con un único parámetro (conversores simples y validaciones básicas).
"""

from Proyecto_AsistentePersonal.funciones import (
    celsius_a_fahrenheit,
    celsius_a_kelvin,
    fahrenheit_a_celsius,
    horas_a_segundos,
    km_a_metros,
    km_a_millas,
    minutos_a_horas_minutos,
)


def main() -> None:
    """Programa de prueba para las funciones con un parámetro."""
    print("=== PRUEBA DE FUNCIONES CON UN PARÁMETRO ===\n")

    # Pruebas de temperatura
    for temp_c in (0, 25, 100):
        print(f"{temp_c} °C -> {celsius_a_fahrenheit(temp_c)} °F | {celsius_a_kelvin(temp_c)} K")
    print(f"77 °F -> {fahrenheit_a_celsius(77)} °C")

    # Pruebas de tiempo (incluyendo retorno múltiple horas, minutos)
    for mins in (45, 90, 135):
        h, m = minutos_a_horas_minutos(mins)
        print(f"{mins} minutos -> {h} h {m:02d} min")
    print(f"1.5 horas -> {horas_a_segundos(1.5)} segundos")

    # Pruebas de distancia
    for km in (5, 10, 21.1):
        print(f"{km} km -> {km_a_millas(km)} millas | {km_a_metros(km)} metros")

    # Comprobación de validación ante dato inválido
    print("\nComprobación de validación (temperatura bajo cero absoluto):")
    try:
        celsius_a_fahrenheit(-300)
    except ValueError as error:
        print(f"Error capturado correctamente: {error}")


if __name__ == "__main__":
    main()
