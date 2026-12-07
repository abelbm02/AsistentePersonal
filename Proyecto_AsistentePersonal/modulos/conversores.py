"""Módulo 3: Conversores cotidianos (temperaturas, tiempos y distancias)."""

from .validaciones import pedir_decimal, pedir_entero


def celsius_a_fahrenheit(celsius: float) -> float:
    """Convierte grados Celsius a Fahrenheit (función de un parámetro)."""
    if celsius < -273.15:
        raise ValueError("La temperatura no puede ser inferior al cero absoluto (-273.15 °C).")
    return round((celsius * 9 / 5) + 32, 2)


def fahrenheit_a_celsius(fahrenheit: float) -> float:
    """Convierte grados Fahrenheit a Celsius."""
    celsius = (fahrenheit - 32) * 5 / 9
    if celsius < -273.15:
        raise ValueError("La temperatura no puede ser inferior al cero absoluto.")
    return round(celsius, 2)


def celsius_a_kelvin(celsius: float) -> float:
    """Convierte grados Celsius a Kelvin."""
    if celsius < -273.15:
        raise ValueError("La temperatura no puede ser inferior al cero absoluto (-273.15 °C).")
    return round(celsius + 273.15, 2)


def kelvin_a_celsius(kelvin: float) -> float:
    """Convierte Kelvin a grados Celsius."""
    if kelvin < 0:
        raise ValueError("Los grados Kelvin no pueden ser negativos.")
    return round(kelvin - 273.15, 2)


def convertir_temperatura(valor: float, origen: str, destino: str) -> float:
    """Convierte una temperatura entre C, F y K usando Celsius como escala intermedia."""
    origen = origen.strip().upper()
    destino = destino.strip().upper()
    escalas = {"C", "F", "K"}
    if origen not in escalas or destino not in escalas:
        raise ValueError("Las escalas válidas son 'C', 'F' y 'K'.")

    if origen == "C":
        celsius = valor
    elif origen == "F":
        celsius = fahrenheit_a_celsius(valor)
    else:
        celsius = kelvin_a_celsius(valor)

    if celsius < -273.15:
        raise ValueError("La temperatura no puede ser inferior al cero absoluto.")

    if destino == "C":
        return round(celsius, 2)
    if destino == "F":
        return celsius_a_fahrenheit(celsius)
    return celsius_a_kelvin(celsius)


def minutos_a_horas_minutos(minutos: int) -> tuple[int, int]:
    """Convierte minutos totales en una tupla (horas, minutos_restantes)."""
    if minutos < 0:
        raise ValueError("Los minutos no pueden ser negativos.")
    horas, restantes = divmod(minutos, 60)
    return horas, restantes


def horas_a_segundos(horas: float) -> float:
    """Convierte horas a segundos."""
    if horas < 0:
        raise ValueError("Las horas no pueden ser negativas.")
    return round(horas * 3600, 2)


def km_a_millas(km: float) -> float:
    """Convierte kilómetros a millas."""
    if km < 0:
        raise ValueError("La distancia no puede ser negativa.")
    return round(km * 0.621371, 4)


def millas_a_km(millas: float) -> float:
    """Convierte millas a kilómetros."""
    if millas < 0:
        raise ValueError("La distancia no puede ser negativa.")
    return round(millas / 0.621371, 4)


def km_a_metros(km: float) -> float:
    """Convierte kilómetros a metros."""
    if km < 0:
        raise ValueError("La distancia no puede ser negativa.")
    return round(km * 1000, 2)


def metros_a_km(metros: float) -> float:
    """Convierte metros a kilómetros."""
    if metros < 0:
        raise ValueError("La distancia no puede ser negativa.")
    return round(metros / 1000, 4)


def convertir_distancia(valor: float, origen: str, destino: str) -> float:
    """Convierte distancias entre km, millas (mi) y metros (m)."""
    if valor < 0:
        raise ValueError("La distancia no puede ser negativa.")

    factores_a_metros = {
        "m": 1.0,
        "km": 1000.0,
        "mi": 1609.344,
    }
    origen = origen.strip().lower()
    destino = destino.strip().lower()
    if origen not in factores_a_metros or destino not in factores_a_metros:
        raise ValueError("Unidades válidas: 'km', 'mi', 'm'.")

    en_metros = valor * factores_a_metros[origen]
    return round(en_metros / factores_a_metros[destino], 4)


def menu_conversores() -> None:
    """Submenú interactivo para conversores de temperatura, tiempo y distancia."""
    while True:
        print("\n--- CONVERSORES ---")
        print("1. Convertir temperaturas (°C, °F, K)")
        print("2. Convertir tiempo (minutos -> h:min y horas -> segundos)")
        print("3. Convertir distancias (km, millas, metros)")
        print("0. Volver al menú principal")

        opcion = pedir_entero("Elige una opción: ", minimo=0, maximo=3)
        if opcion == 0:
            break

        try:
            if opcion == 1:
                print("Unidades: 1) Celsius (C)  2) Fahrenheit (F)  3) Kelvin (K)")
                mapa = {1: "C", 2: "F", 3: "K"}
                orig = mapa[pedir_entero("Unidad origen (1-3): ", minimo=1, maximo=3)]
                dest = mapa[pedir_entero("Unidad destino (1-3): ", minimo=1, maximo=3)]
                valor = pedir_decimal(f"Introduce temperatura en {orig}: ")
                resultado = convertir_temperatura(valor, orig, dest)
                print(f"Resultado: {valor} {orig} = {resultado} {dest}")

            elif opcion == 2:
                print("1) Minutos a horas:minutos  2) Horas a segundos")
                sub = pedir_entero("Elige conversión (1-2): ", minimo=1, maximo=2)
                if sub == 1:
                    mins = pedir_entero("Minutos totales: ", minimo=0)
                    horas, rest = minutos_a_horas_minutos(mins)
                    print(f"{mins} minutos equivalen a {horas} h y {rest:02d} min.")
                else:
                    hrs = pedir_decimal("Horas: ", minimo=0)
                    segs = horas_a_segundos(hrs)
                    print(f"{hrs} horas equivalen a {segs:.2f} segundos.")

            elif opcion == 3:
                print("Unidades: 1) Kilómetros (km)  2) Millas (mi)  3) Metros (m)")
                mapa = {1: "km", 2: "mi", 3: "m"}
                orig = mapa[pedir_entero("Unidad origen (1-3): ", minimo=1, maximo=3)]
                dest = mapa[pedir_entero("Unidad destino (1-3): ", minimo=1, maximo=3)]
                valor = pedir_decimal(f"Introduce distancia en {orig}: ", minimo=0)
                resultado = convertir_distancia(valor, orig, dest)
                print(f"Resultado: {valor} {orig} = {resultado} {dest}")
        except ValueError as error:
            print(f"Error en la conversión: {error}")
