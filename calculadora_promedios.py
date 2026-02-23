def ingresar_calificaciones():
    """
    Permite al usuario ingresar nombres de materias y sus calificaciones.
    Después de cada materia, pregunta si desea continuar o ver el resumen.

    Retorna:
        tuple: (lista_materias, lista_calificaciones)
    """
    materias = []
    calificaciones = []

    print("=" * 50)
    print("CALCULADORA DE PROMEDIOS ESCOLARES")
    print("=" * 50)
    print("Ingrese las materias y sus calificaciones (0-10)\n")

    while True:
        # Solicitar nombre de la materia
        materia = input("Nombre de la materia (o 'salir' para terminar): ").strip()

        if materia.lower() == "salir":
            break

        if not materia:
            print("Error: Por favor ingrese un nombre válido de materia.\n")
            continue

        # Solicitar y validar calificación
        calificacion_valida = False
        while not calificacion_valida:
            try:
                calificacion = float(input(f"Calificación para {materia} (0-10): "))

                if 0 <= calificacion <= 10:
                    materias.append(materia)
                    calificaciones.append(calificacion)
                    print(f"✓ {materia}: {calificacion} registrada")
                    calificacion_valida = True
                else:
                    print("Error: La calificación debe estar entre 0 y 10.\n")
            except ValueError:
                print("Error: Por favor ingrese un número válido.\n")

        # Preguntar si desea continuar (solo si hay al menos una materia)
        if len(materias) > 0:
            continuar = True
            while continuar:
                opcion = input("\n¿Desea agregar otra materia? (s/n): ").strip().lower()
                if opcion in ["s", "si", "sí"]:
                    print()
                    continuar = False
                elif opcion in ["n", "no"]:
                    return materias, calificaciones
                else:
                    print("Error: Por favor ingrese 's' o 'n'.\n")

    return materias, calificaciones


def calcular_promedio(calificaciones):
    """
    Calcula el promedio de una lista de calificaciones.

    Argumentos:
        calificaciones (list): Lista de calificaciones

    Retorna:
        float: El promedio de las calificaciones
    """
    if len(calificaciones) == 0:
        return 0

    suma = sum(calificaciones)
    promedio = suma / len(calificaciones)
    return promedio


def determinar_estado(calificaciones, umbral=5.0):
    """
    Determina qué materias están aprobadas y reprobadas según el umbral.

    Argumentos:
        calificaciones (list): Lista de calificaciones
        umbral (float): Valor mínimo para aprobar (default: 5.0)

    Retorna:
        tuple: (lista_aprobadas, lista_reprobadas) con índices
    """
    aprobadas = []
    reprobadas = []

    for indice, calificacion in enumerate(calificaciones):
        if calificacion >= umbral:
            aprobadas.append(indice)
        else:
            reprobadas.append(indice)

    return aprobadas, reprobadas


def encontrar_extremos(calificaciones):
    """
    Identifica los índices de la calificación máxima y mínima.

    Argumentos:
        calificaciones (list): Lista de calificaciones

    Retorna:
        tuple: (índice_máxima, índice_mínima)
    """
    if len(calificaciones) == 0:
        return None, None

    indice_maxima = calificaciones.index(max(calificaciones))
    indice_minima = calificaciones.index(min(calificaciones))

    return indice_maxima, indice_minima


def mostrar_resumen(materias, calificaciones):
    """
    Muestra un resumen completo de los resultados.

    Argumentos:
        materias (list): Lista de nombres de materias
        calificaciones (list): Lista de calificaciones
    """
    # Validar si hay datos
    if len(materias) == 0:
        print("\n" + "=" * 50)
        print("RESUMEN FINAL")
        print("=" * 50)
        print("No se ingresaron materias. El programa finalizará.")
        return

    # Calcular promedio
    promedio = calcular_promedio(calificaciones)

    # Determinar estado (aprobadas/reprobadas)
    aprobadas, reprobadas = determinar_estado(calificaciones)

    # Encontrar extremos
    indice_max, indice_min = encontrar_extremos(calificaciones)

    # Mostrar resumen
    print("\n" + "=" * 50)
    print("RESUMEN FINAL")
    print("=" * 50)

    # 1. Mostrar todas las materias con sus calificaciones
    print("\n1. MATERIAS Y CALIFICACIONES:")
    print("-" * 50)
    for i, (materia, calificacion) in enumerate(zip(materias, calificaciones)):
        print(f"   {i + 1}. {materia:.<35} {calificacion:.1f}")

    # 2. Mostrar promedio general
    print("\n2. PROMEDIO GENERAL:")
    print("-" * 50)
    print(f"   Promedio: {promedio:.2f}")

    # 3. Mostrar aprobadas y reprobadas
    print("\n3. ESTADO DE MATERIAS:")
    print("-" * 50)

    print("   APROBADAS:")
    if len(aprobadas) > 0:
        for indice in aprobadas:
            print(f"      • {materias[indice]}: {calificaciones[indice]:.1f}")
    else:
        print("      • No hay materias aprobadas")

    print("\n   REPROBADAS:")
    if len(reprobadas) > 0:
        for indice in reprobadas:
            print(f"      • {materias[indice]}: {calificaciones[indice]:.1f}")
    else:
        print("      • No hay materias reprobadas")

    # 4. Mostrar calificación máxima y mínima
    print("\n4. CALIFICACIONES EXTREMAS:")
    print("-" * 50)
    print(
        f"   Mejor calificación: {materias[indice_max]} ({calificaciones[indice_max]:.1f})"
    )
    print(
        f"   Peor calificación:  {materias[indice_min]} ({calificaciones[indice_min]:.1f})"
    )

    print("\n" + "=" * 50)


def main():
    """
    Función principal que orquesta el programa.
    """
    # Ingresar calificaciones
    materias, calificaciones = ingresar_calificaciones()

    # Mostrar resumen
    mostrar_resumen(materias, calificaciones)

    # Mensaje de despedida
    print("\n¡Gracias por usar la calculadora de promedios!")
    print("Hasta luego.\n")


if __name__ == "__main__":
    main()
