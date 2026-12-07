"""Problema 1. Evaluación del compromiso de clientes.

Estudiante: JHORMAN SNEYDER OVIEDO.
"""

# Cada fila contiene [ID del cliente, duración en segundos, número de clics].
SESIONES = [
    ["C201", 210, 13],
    ["C202", 59, 6],
    ["C203", 235, 2],
    ["C204", 180, 9],
    ["C205", 181, 8],
    ["C206", 60, 3],
    ["C207", 181, 9],
]


def clasificar_compromiso(duracion_segundos, clics):
    """Clasifica una sesión como Alto, Bajo o Medio."""
    if duracion_segundos > 180 and clics > 8:
        return "Alto"
    if duracion_segundos < 60 or clics < 3:
        return "Bajo"
    return "Medio"


def mostrar_informe(sesiones):
    """Muestra el ID y la clasificación de cada sesión."""
    print("Informe de compromiso de clientes")
    print(f"{'ID del cliente':<17} {'Nivel de compromiso'}")
    for id_cliente, duracion_segundos, clics in sesiones:
        nivel = clasificar_compromiso(duracion_segundos, clics)
        print(f"{id_cliente:<17} {nivel}")


if __name__ == "__main__":
    mostrar_informe(SESIONES)
