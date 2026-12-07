"""
AP_SinParametros.py
Funciones sin parámetros del Asistente Personal (menús, cabeceras y mensajes informativos).
"""

from Proyecto_AsistentePersonal.funciones import (
    mostrar_banner,
    mostrar_despedida,
    mostrar_menu_principal,
)


def mostrar_consejo_uso() -> None:
    """Imprime recomendaciones básicas de uso del asistente (sin parámetros)."""
    print("\n[Consejo] Todos los cambios en agenda, productos, economía y entrenos")
    print("          se guardan automáticamente en la carpeta 'datos/'.")


def mostrar_separador() -> None:
    """Imprime una línea separadora visual (sin parámetros)."""
    print("-" * 52)


def main() -> None:
    """Programa de prueba para las funciones sin parámetros."""
    print("=== PRUEBA DE FUNCIONES SIN PARÁMETROS ===\n")
    mostrar_banner()
    mostrar_consejo_uso()
    mostrar_separador()
    mostrar_menu_principal()
    mostrar_separador()
    mostrar_despedida()


if __name__ == "__main__":
    main()
