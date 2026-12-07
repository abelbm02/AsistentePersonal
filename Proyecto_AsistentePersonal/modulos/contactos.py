"""Módulo 4: Agenda de contactos (registro, búsqueda y ordenación)."""

from .almacenamiento import cargar_datos, guardar_datos
from .validaciones import pedir_entero, pedir_texto

ARCHIVO_CONTACTOS = "contactos.json"


def agregar_contacto(
    contactos: list[dict],
    nombre: str,
    telefono: str,
    etiqueta: str = "General",
    email: str = "",
) -> dict:
    """Crea y añade un nuevo contacto a la lista si el nombre no está repetido."""
    nombre_limpio = nombre.strip()
    if not nombre_limpio:
        raise ValueError("El nombre del contacto no puede estar vacío.")
    if not telefono.strip():
        raise ValueError("El teléfono no puede estar vacío.")

    if any(c["nombre"].lower() == nombre_limpio.lower() for c in contactos):
        raise ValueError(f"Ya existe un contacto llamado '{nombre_limpio}'.")

    contacto = {
        "nombre": nombre_limpio,
        "telefono": telefono.strip(),
        "etiqueta": etiqueta.strip() or "General",
        "email": email.strip(),
    }
    contactos.append(contacto)
    return contacto


def buscar_contactos(contactos: list[dict], consulta: str) -> list[dict]:
    """Busca contactos cuyo nombre o etiqueta contenga el texto indicado (usa lambda)."""
    texto = consulta.strip().lower()
    if not texto:
        return []
    return list(
        filter(
            lambda c: texto in c["nombre"].lower() or texto in c.get("etiqueta", "").lower(),
            contactos,
        )
    )


def ordenar_contactos(contactos: list[dict], criterio: str = "nombre") -> list[dict]:
    """Ordena los contactos alfabéticamente usando una función lambda."""
    if criterio == "etiqueta":
        return sorted(contactos, key=lambda c: (c.get("etiqueta", "").lower(), c["nombre"].lower()))
    return sorted(contactos, key=lambda c: c["nombre"].lower())


def eliminar_contacto(contactos: list[dict], nombre: str) -> bool:
    """Elimina un contacto por nombre exacto (sin distinguir mayúsculas). Devuelve True si existía."""
    objetivo = nombre.strip().lower()
    for indice, contacto in enumerate(contactos):
        if contacto["nombre"].lower() == objetivo:
            contactos.pop(indice)
            return True
    return False


def _mostrar_contactos(lista: list[dict]) -> None:
    """Imprime en consola una lista de contactos formateada."""
    if not lista:
        print("No hay contactos que mostrar.")
        return
    for idx, c in enumerate(lista, start=1):
        email_txt = f" | {c['email']}" if c.get("email") else ""
        print(f"  {idx}. {c['nombre']} ({c.get('etiqueta', 'General')}) - Tel: {c['telefono']}{email_txt}")


def menu_contactos() -> None:
    """Submenú interactivo para la agenda de contactos con guardado en JSON."""
    contactos: list[dict] = cargar_datos(ARCHIVO_CONTACTOS, [])
    if not isinstance(contactos, list):
        contactos = []

    while True:
        print(f"\n--- AGENDA DE CONTACTOS ({len(contactos)} guardados) ---")
        print("1. Añadir contacto")
        print("2. Buscar contactos (por nombre o etiqueta)")
        print("3. Listar contactos ordenados alfabéticamente")
        print("4. Listar contactos ordenados por etiqueta")
        print("5. Eliminar contacto")
        print("0. Volver al menú principal")

        opcion = pedir_entero("Elige una opción: ", minimo=0, maximo=5)
        if opcion == 0:
            break

        try:
            if opcion == 1:
                nombre = pedir_texto("Nombre: ")
                telefono = pedir_texto("Teléfono: ")
                etiqueta = pedir_texto("Etiqueta (ej. entreno, familia, trabajo) [General]: ", permitir_vacio=True)
                email = pedir_texto("Email (opcional): ", permitir_vacio=True)
                nuevo = agregar_contacto(contactos, nombre, telefono, etiqueta or "General", email)
                guardar_datos(ARCHIVO_CONTACTOS, contactos)
                print(f"Contacto '{nuevo['nombre']}' guardado correctamente.")

            elif opcion == 2:
                consulta = pedir_texto("Texto a buscar (nombre o etiqueta): ")
                encontrados = buscar_contactos(contactos, consulta)
                print(f"\nResultados ({len(encontrados)}):")
                _mostrar_contactos(encontrados)

            elif opcion == 3:
                print("\nContactos ordenados por nombre:")
                _mostrar_contactos(ordenar_contactos(contactos, "nombre"))

            elif opcion == 4:
                print("\nContactos ordenados por etiqueta:")
                _mostrar_contactos(ordenar_contactos(contactos, "etiqueta"))

            elif opcion == 5:
                nombre = pedir_texto("Nombre exacto del contacto a eliminar: ")
                if eliminar_contacto(contactos, nombre):
                    guardar_datos(ARCHIVO_CONTACTOS, contactos)
                    print(f"Contacto '{nombre}' eliminado.")
                else:
                    print(f"No se encontró ningún contacto llamado '{nombre}'.")
        except ValueError as error:
            print(f"Error en la agenda: {error}")
