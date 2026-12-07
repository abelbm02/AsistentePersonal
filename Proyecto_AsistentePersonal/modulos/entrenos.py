"""Módulo 7: Conteo y análisis de entrenamientos (estadísticas y filtrado con lambda)."""

from .almacenamiento import cargar_datos, guardar_datos
from .validaciones import pedir_decimal, pedir_entero, pedir_lista_numeros, pedir_texto

ARCHIVO_ENTRENOS = "entrenos.json"


def registrar_entreno(
    sesiones: list[dict],
    actividad: str,
    duracion_min: float,
    calorias: float = 0.0,
) -> dict:
    """Registra una nueva sesión de entrenamiento en la lista."""
    nombre = actividad.strip()
    if not nombre:
        raise ValueError("El nombre de la actividad no puede estar vacío.")
    if duracion_min <= 0:
        raise ValueError("La duración debe ser mayor que cero.")
    if calorias < 0:
        raise ValueError("Las calorías no pueden ser negativas.")

    sesion = {
        "actividad": nombre,
        "duracion_min": round(duracion_min, 2),
        "calorias": round(calorias, 2),
    }
    sesiones.append(sesion)
    return sesion


def calcular_estadisticas(valores: list[float]) -> tuple[int, float, float, float, float]:
    """Calcula conteo, suma total, media, mínimo y máximo de una lista de números."""
    if not valores:
        raise ValueError("La lista no puede estar vacía para calcular estadísticas.")

    cantidad = len(valores)
    total = round(sum(valores), 2)
    media = round(total / cantidad, 2)
    minimo = min(valores)
    maximo = max(valores)
    return cantidad, total, media, minimo, maximo


def filtrar_valores_mayores(valores: list[float], umbral: float) -> list[float]:
    """Filtra los valores que igualan o superan un umbral usando una función lambda."""
    return list(filter(lambda x: x >= umbral, valores))


def filtrar_entrenos_por_objetivo(sesiones: list[dict], minimo_minutos: float) -> list[dict]:
    """Filtra sesiones de entrenamiento cuya duración iguala o supera el objetivo (lambda)."""
    if minimo_minutos < 0:
        raise ValueError("El objetivo en minutos no puede ser negativo.")
    return sorted(
        filter(lambda s: s["duracion_min"] >= minimo_minutos, sesiones),
        key=lambda s: s["duracion_min"],
        reverse=True,
    )


def _mostrar_sesiones(sesiones: list[dict]) -> None:
    """Muestra por consola la lista de sesiones registradas."""
    if not sesiones:
        print("No hay sesiones de entrenamiento que mostrar.")
        return
    for idx, s in enumerate(sesiones, start=1):
        cal_txt = f" | {s['calorias']:.0f} kcal" if s.get("calorias", 0) > 0 else ""
        print(f"  {idx}. {s['actividad']} - {s['duracion_min']:.1f} min{cal_txt}")


def menu_entrenos() -> None:
    """Submenú interactivo para conteo y análisis de entrenamientos e información."""
    sesiones: list[dict] = cargar_datos(ARCHIVO_ENTRENOS, [])
    if not isinstance(sesiones, list):
        sesiones = []

    while True:
        print(f"\n--- ANÁLISIS DE INFORMACIÓN Y ENTRENOS ({len(sesiones)} sesiones) ---")
        print("1. Registrar sesión de entrenamiento")
        print("2. Ver estadísticas de mis entrenos")
        print("3. Filtrar entrenos por duración mínima")
        print("4. Analizar y filtrar una lista rápida de números")
        print("0. Volver al menú principal")

        opcion = pedir_entero("Elige una opción: ", minimo=0, maximo=4)
        if opcion == 0:
            break

        try:
            if opcion == 1:
                actividad = pedir_texto("Actividad (ej. Carrera, Pesas, Ciclismo): ")
                duracion = pedir_decimal("Duración (minutos): ", minimo=0, permitir_cero=False)
                calorias = pedir_decimal("Calorías estimadas [0 si no lo sabes]: ", minimo=0)
                nueva = registrar_entreno(sesiones, actividad, duracion, calorias)
                guardar_datos(ARCHIVO_ENTRENOS, sesiones)
                print(f"Sesión '{nueva['actividad']}' ({nueva['duracion_min']} min) guardada.")

            elif opcion == 2:
                if not sesiones:
                    print("Todavía no hay entrenos registrados.")
                    continue
                duraciones = [float(s["duracion_min"]) for s in sesiones]
                cantidad, total, media, minimo, maximo = calcular_estadisticas(duraciones)
                print("\nResumen de entrenamientos:")
                _mostrar_sesiones(sesiones)
                print(
                    f"\nTotal sesiones: {cantidad} | Tiempo acumulado: {total:.1f} min | "
                    f"Media: {media:.1f} min | Mín: {minimo:.1f} min | Máx: {maximo:.1f} min"
                )

            elif opcion == 3:
                if not sesiones:
                    print("Todavía no hay entrenos registrados.")
                    continue
                objetivo = pedir_decimal("Duración mínima objetivo (minutos): ", minimo=0)
                filtradas = filtrar_entrenos_por_objetivo(sesiones, objetivo)
                print(f"\nSesiones de al menos {objetivo:.1f} min ({len(filtradas)}):")
                _mostrar_sesiones(filtradas)

            elif opcion == 4:
                numeros = pedir_lista_numeros("Introduce números separados por comas o espacios: ")
                cantidad, total, media, minimo, maximo = calcular_estadisticas(numeros)
                print(
                    f"Cantidad: {cantidad} | Suma: {total} | Media: {media} | "
                    f"Mín: {minimo} | Máx: {maximo}"
                )
                umbral = pedir_decimal("Introduce un umbral para filtrar valores (>=): ")
                filtrados = filtrar_valores_mayores(numeros, umbral)
                print(f"Valores >= {umbral}: {filtrados}")
        except ValueError as error:
            print(f"Error en análisis: {error}")
