def clasificar_compromiso(duracion, clics):
    """Evalúa el nivel de compromiso de una sesión según su duración y clics.

    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics (int): Cantidad de clics realizados.

    Retorna:
        str: Clasificación ('Alto', 'Bajo' o 'Medio').
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """Procesa la matriz de sesiones e imprime el informe final."""
    print("=" * 45)
    print(f"{'ID DEL CLIENTE':<20} | {'NIVEL DE COMPROMISO':<20}")
    print("=" * 45)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamada al módulo de clasificación
        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<20} | {nivel:<20}")

    print("=" * 45)


# --- Bloque principal de ejecución ---
if __name__ == "__main__":
    # Matriz inicial: [ID del Cliente, Duración (segundos), Número de clics]
    datos_sesiones = [
        ["CLI-001", 240, 12],  # Cumple Alto (>180s y >8 clics)
        ["CLI-002", 45, 5],  # Cumple Bajo (<60s)
        ["CLI-003", 120, 6],  # Cumple Medio (valores intermedios)
        ["CLI-004", 300, 2],  # Cumple Bajo (<3 clics, aunque tenga mucha duración)
        ["CLI-005", 180, 8],  # Cumple Medio (en el límite exacto)
        ["CLI-006", 195, 10],  # Cumple Alto (>180s y >8 clics)
    ]

    # Ejecutar la herramienta y mostrar el informe
    generar_informe(datos_sesiones)
