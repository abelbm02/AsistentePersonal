"""
AP_Recursividad.py
Funciones recursivas con su caso base (factorial, Fibonacci y MCD).
"""

from Proyecto_AsistentePersonal.funciones import (
    factorial_recursivo,
    fibonacci_recursivo,
    mcd_recursivo,
    serie_fibonacci,
)


def main() -> None:
    """Programa de prueba para funciones recursivas."""
    print("=== PRUEBA DE FUNCIONES RECURSIVAS ===\n")

    # 1. Factorial recursivo (caso base: n <= 1 -> 1)
    print("1) Factorial recursivo:")
    for n in (0, 1, 5, 7):
        print(f"  factorial({n}) = {factorial_recursivo(n)}")

    # 2. Fibonacci recursivo (casos base: n == 0 -> 0, n == 1 -> 1)
    print("\n2) Sucesión de Fibonacci recursiva:")
    print(f"  Término 8 -> fibonacci(8) = {fibonacci_recursivo(8)}")
    print(f"  Primeros 10 términos -> {serie_fibonacci(10)}")

    # 3. MCD recursivo - algoritmo de Euclides (caso base: b == 0 -> abs(a))
    print("\n3) Máximo Común Divisor (MCD) recursivo:")
    for a, b in ((48, 18), (100, 25), (17, 13), (-36, 24)):
        print(f"  MCD({a}, {b}) = {mcd_recursivo(a, b)}")

    # 4. Validación de casos inválidos
    print("\n4) Validación de errores:")
    try:
        factorial_recursivo(-3)
    except ValueError as error:
        print(f"  Factorial negativo capturado: {error}")


if __name__ == "__main__":
    main()
