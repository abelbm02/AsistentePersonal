"""
Módulo central de funciones del Asistente Personal.
Centraliza y reexporta las funciones de los distintos módulos temáticos,
e incluye funciones sin parámetros para mostrar la interfaz del menú.
"""

try:
    from .modulos.almacenamiento import cargar_datos, guardar_datos, obtener_ruta_datos
    from .modulos.compras import (
        calcular_precio_final,
        calcular_total_cesta,
        comparar_precio_unidad,
        menu_compras,
    )
    from .modulos.contactos import (
        agregar_contacto,
        buscar_contactos,
        eliminar_contacto,
        menu_contactos,
        ordenar_contactos,
    )
    from .modulos.conversores import (
        celsius_a_fahrenheit,
        celsius_a_kelvin,
        convertir_distancia,
        convertir_temperatura,
        fahrenheit_a_celsius,
        horas_a_segundos,
        kelvin_a_celsius,
        km_a_metros,
        km_a_millas,
        menu_conversores,
        metros_a_km,
        millas_a_km,
        minutos_a_horas_minutos,
    )
    from .modulos.economia import (
        analizar_presupuesto,
        calcular_reparto_cuenta,
        menu_economia,
        sumar_gastos,
    )
    from .modulos.entrenos import (
        calcular_estadisticas,
        filtrar_entrenos_por_objetivo,
        filtrar_valores_mayores,
        menu_entrenos,
        registrar_entreno,
    )
    from .modulos.matematicas import (
        factorial_recursivo,
        fibonacci_recursivo,
        mcd_recursivo,
        menu_matematicas,
        serie_fibonacci,
    )
    from .modulos.productos import (
        actualizar_stock,
        buscar_productos,
        crear_producto,
        menu_productos,
        productos_stock_bajo,
        registrar_producto,
    )
    from .modulos.validaciones import (
        pedir_confirmacion,
        pedir_decimal,
        pedir_entero,
        pedir_lista_numeros,
        pedir_texto,
    )
except ImportError:
    from modulos.almacenamiento import cargar_datos, guardar_datos, obtener_ruta_datos
    from modulos.compras import (
        calcular_precio_final,
        calcular_total_cesta,
        comparar_precio_unidad,
        menu_compras,
    )
    from modulos.contactos import (
        agregar_contacto,
        buscar_contactos,
        eliminar_contacto,
        menu_contactos,
        ordenar_contactos,
    )
    from modulos.conversores import (
        celsius_a_fahrenheit,
        celsius_a_kelvin,
        convertir_distancia,
        convertir_temperatura,
        fahrenheit_a_celsius,
        horas_a_segundos,
        kelvin_a_celsius,
        km_a_metros,
        km_a_millas,
        menu_conversores,
        metros_a_km,
        millas_a_km,
        minutos_a_horas_minutos,
    )
    from modulos.economia import (
        analizar_presupuesto,
        calcular_reparto_cuenta,
        menu_economia,
        sumar_gastos,
    )
    from modulos.entrenos import (
        calcular_estadisticas,
        filtrar_entrenos_por_objetivo,
        filtrar_valores_mayores,
        menu_entrenos,
        registrar_entreno,
    )
    from modulos.matematicas import (
        factorial_recursivo,
        fibonacci_recursivo,
        mcd_recursivo,
        menu_matematicas,
        serie_fibonacci,
    )
    from modulos.productos import (
        actualizar_stock,
        buscar_productos,
        crear_producto,
        menu_productos,
        productos_stock_bajo,
        registrar_producto,
    )
    from modulos.validaciones import (
        pedir_confirmacion,
        pedir_decimal,
        pedir_entero,
        pedir_lista_numeros,
        pedir_texto,
    )


def mostrar_banner() -> None:
    """Muestra la cabecera de bienvenida del programa (función sin parámetros)."""
    print("=" * 52)
    print("         MI ASISTENTE PERSONAL EN PYTHON")
    print("=" * 52)


def mostrar_menu_principal() -> None:
    """Imprime las opciones del menú principal (función sin parámetros)."""
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Gestión de compras (precios, descuentos e IVA)")
    print("2. Gestión económica (presupuesto, gastos y cuentas)")
    print("3. Conversores (temperaturas, tiempos y distancias)")
    print("4. Agenda de contactos (registro, búsqueda y orden)")
    print("5. Gestión de productos (inventario y alertas de stock)")
    print("6. Utilidades matemáticas (factorial, Fibonacci y MCD)")
    print("7. Análisis de información y entrenamientos")
    print("8. Salir")


def mostrar_despedida() -> None:
    """Muestra un mensaje de cierre al finalizar el asistente (función sin parámetros)."""
    print("\nGracias por usar Mi Asistente Personal. ¡Hasta pronto!")
