"""Utilidades de persistencia en archivos JSON (cargar y guardar datos)."""

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

CARPETA_DATOS = Path(__file__).resolve().parent.parent / "datos"


def obtener_ruta_datos(nombre_archivo: str) -> Path:
    """Devuelve la ruta completa dentro de la carpeta datos/ asegurando que exista."""
    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)
    if not nombre_archivo.endswith(".json"):
        nombre_archivo = f"{nombre_archivo}.json"
    return CARPETA_DATOS / nombre_archivo


def cargar_datos(nombre_archivo: str, valor_por_defecto: Any = None) -> Any:
    """Carga datos desde un archivo JSON o devuelve una copia del valor por defecto."""
    defecto = [] if valor_por_defecto is None else deepcopy(valor_por_defecto)
    ruta = obtener_ruta_datos(nombre_archivo)

    if not ruta.exists():
        return defecto

    try:
        contenido = ruta.read_text(encoding="utf-8").strip()
        if not contenido:
            return defecto
        return json.loads(contenido)
    except (json.JSONDecodeError, OSError):
        return defecto


def guardar_datos(nombre_archivo: str, datos: Any) -> bool:
    """Guarda los datos proporcionados en un archivo JSON formateado."""
    ruta = obtener_ruta_datos(nombre_archivo)
    try:
        ruta.write_text(
            json.dumps(datos, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        return True
    except OSError as error:
        print(f"Error al guardar en '{ruta.name}': {error}")
        return False
