"""Módulo 6: Utilidades matemáticas (factorial, Fibonacci y MCD recursivos)."""

from .validaciones import pedir_entero


def factorial_recursivo(n: int) -> int:
    """Calcula el factorial de n de forma recursiva.

    Caso base: si n es 0 o 1, devuelve 1.
    """
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if n <= 1:
        return 1
    return n * factorial_recursivo(n - 1)


def fibonacci_recursivo(n: int) -> int:
    """Devuelve el término n-ésimo de la sucesión de Fibonacci de forma recursiva.

    Casos base: fibonacci(0) = 0 y fibonacci(1) = 1.
    """
    if n < 0:
        raise ValueError("La posición en Fibonacci debe ser mayor o igual que 0.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_recursivo(n - 1) + fibonacci_recursivo(n - 2)


def serie_fibonacci(cantidad: int) -> list[int]:
    """Genera los primeros 'cantidad' términos de Fibonacci usando recursividad."""
    if cantidad <= 0:
        raise ValueError("La cantidad de términos debe ser al menos 1.")
    return [fibonacci_recursivo(i) for i in range(cantidad)]


def mcd_recursivo(a: int, b: int) -> int:
    """Calcula el Máximo Común Divisor (MCD) mediante el algoritmo de Euclides recursivo.

    Caso base: si b == 0, el MCD es abs(a).
    """
    if a == 0 and b == 0:
        raise ValueError("El MCD de 0 y 0 no está definido.")
    a, b = abs(a), abs(b)
    if b == 0:
        return a
    return mcd_recursivo(b, a % b)


def menu_matematicas() -> None:
    """Submenú interactivo para las utilidades matemáticas recursivas."""
    while True:
        print("\n--- UTILIDADES MATEMÁTICAS (RECURSIVIDAD) ---")
        print("1. Calcular factorial (n!)")
        print("2. Calcular serie de Fibonacci")
        print("3. Calcular Máximo Común Divisor (MCD)")
        print("0. Volver al menú principal")

        opcion = pedir_entero("Elige una opción: ", minimo=0, maximo=3)
        if opcion == 0:
            break

        try:
            if opcion == 1:
                n = pedir_entero("Introduce un entero (>= 0, máx 500): ", minimo=0, maximo=500)
                print(f"{n}! = {factorial_recursivo(n)}")

            elif opcion == 2:
                # Limitamos a 30 términos para evitar tiempos altos en recursión pura sin caché.
                cantidad = pedir_entero("¿Cuántos términos quieres ver? (1-30): ", minimo=1, maximo=30)
                serie = serie_fibonacci(cantidad)
                print(f"Serie de Fibonacci ({cantidad} términos): {serie}")

            elif opcion == 3:
                a = pedir_entero("Primer número entero: ")
                b = pedir_entero("Segundo número entero: ")
                resultado = mcd_recursivo(a, b)
                print(f"MCD({a}, {b}) = {resultado}")
        except ValueError as error:
            print(f"Error matemático: {error}")
