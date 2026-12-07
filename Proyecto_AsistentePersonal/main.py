"""
Punto de entrada principal de Mi Asistente Personal.
Ejecuta el menú interactivo en consola conectando todos los módulos.
"""

try:
    from .funciones import (
        menu_compras,
        menu_contactos,
        menu_conversores,
        menu_economia,
        menu_entrenos,
        menu_matematicas,
        menu_productos,
        mostrar_banner,
        mostrar_despedida,
        mostrar_menu_principal,
        pedir_entero,
    )
except ImportError:
    from funciones import (
        menu_compras,
        menu_contactos,
        menu_conversores,
        menu_economia,
        menu_entrenos,
        menu_matematicas,
        menu_productos,
        mostrar_banner,
        mostrar_despedida,
        mostrar_menu_principal,
        pedir_entero,
    )


def main() -> None:
    """Bucle principal del asistente personal."""
    mostrar_banner()

    acciones = {
        1: menu_compras,
        2: menu_economia,
        3: menu_conversores,
        4: menu_contactos,
        5: menu_productos,
        6: menu_matematicas,
        7: menu_entrenos,
    }

    while True:
        mostrar_menu_principal()
        opcion = pedir_entero("Selecciona una opción (1-8): ", minimo=1, maximo=8)

        if opcion == 8:
            mostrar_despedida()
            break

        accion = acciones[opcion]
        accion()


if __name__ == "__main__":
    main()
