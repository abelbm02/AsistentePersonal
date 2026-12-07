"""Utilidades de validación de entradas por consola y menús."""


def pedir_entero(mensaje: str, minimo: int | None = None, maximo: int | None = None) -> int:
    """Solicita un número entero por consola validando formato y rango."""
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada)
        except ValueError:
            print("Error: introduce un número entero válido.")
            continue

        if minimo is not None and valor < minimo:
            print(f"Error: el valor debe ser mayor o igual que {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"Error: el valor debe ser menor o igual que {maximo}.")
            continue
        return valor


def pedir_decimal(
    mensaje: str,
    minimo: float | None = None,
    maximo: float | None = None,
    permitir_cero: bool = True,
) -> float:
    """Solicita un número decimal por consola aceptando coma o punto."""
    while True:
        entrada = input(mensaje).strip().replace(",", ".")
        try:
            valor = float(entrada)
        except ValueError:
            print("Error: introduce un número válido.")
            continue

        if not permitir_cero and valor == 0:
            print("Error: el valor no puede ser cero.")
            continue
        if minimo is not None and valor < minimo:
            print(f"Error: el valor debe ser mayor o igual que {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"Error: el valor debe ser menor o igual que {maximo}.")
            continue
        return valor


def pedir_texto(mensaje: str, permitir_vacio: bool = False) -> str:
    """Solicita una cadena de texto por consola evitando entradas vacías si se requiere."""
    while True:
        texto = input(mensaje).strip()
        if texto or permitir_vacio:
            return texto
        print("Error: este campo no puede estar vacío.")


def pedir_confirmacion(mensaje: str) -> bool:
    """Solicita confirmación sí/no por consola y devuelve True o False."""
    while True:
        respuesta = input(f"{mensaje} (s/n): ").strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Error: responde con 's' o 'n'.")


def pedir_lista_numeros(mensaje: str, minimo: float | None = None) -> list[float]:
    """Solicita varios números separados por comas o espacios y valida cada uno."""
    while True:
        entrada = input(mensaje).strip()
        if not entrada:
            print("Error: introduce al menos un número.")
            continue

        # Permitir separar por comas o espacios, manteniendo puntos decimales.
        partes = entrada.replace(",", " ").split()
        numeros: list[float] = []
        valido = True

        for parte in partes:
            try:
                num = float(parte)
            except ValueError:
                print(f"Error: '{parte}' no es un número válido.")
                valido = False
                break

            if minimo is not None and num < minimo:
                print(f"Error: todos los valores deben ser >= {minimo} (recibido {num}).")
                valido = False
                break
            numeros.append(num)

        if valido and numeros:
            return numeros
