# Solución al Problema 1 - Evaluación Final POA
# Estudiante: [Tu Nombre]

def calcular_clasificacion(duracion, clics):
    """
    Módulo (función) para calcular la clasificación de compromiso basándose en duración y clics.
    """
    # Clasificar como "Alto" (si Duración > 180s y Clics > 8)
    if duracion > 180 and clics > 8:
        return "Alto"
    # Clasificar como "Bajo" (si Duración < 60s o Clics < 3)
    elif duracion < 60 or clics < 3:
        return "Bajo"
    # Clasificar como "Medio" en todos los demás casos
    else:
        return "Medio"

def main():
    # Datos Iniciales: Matriz con al menos 5 filas de datos.
    # Formato: [ID Cliente, Duración (segundos), Eventos Clics]
    sesiones = [
        [1001, 200, 10],  # Alto (Duración > 180 y Clics > 8)
        [1002, 45, 5],    # Bajo (Duración < 60)
        [1003, 120, 2],   # Bajo (Clics < 3)
        [1004, 150, 5],   # Medio (No cumple las anteriores)
        [1005, 190, 9]    # Alto (Duración > 180 y Clics > 8)
    ]

    print("--- Informe de Compromiso de Clientes ---")
    print("ID Cliente \| Clasificación")
    print("-" * 35)

    # Procesar la matriz
    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado al módulo
        clasificacion = calcular_clasificacion(duracion, clics)
        
        # Generar informe listando el ID del cliente y su clasificación final
        print(f"{id_cliente}       \| {clasificacion}")

if __name__ == "__main__":
    main()