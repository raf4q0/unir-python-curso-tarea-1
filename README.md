# Calculadora de Promedios Escolares

Un programa interactivo en Python para calcular promedios escolares, identificar materias aprobadas/reprobadas y analizar el desempeño académico.

## ¿Qué hace?

El programa permite:
- Ingresar múltiples materias con sus calificaciones
- Calcular el promedio general automáticamente
- Identificar qué materias están aprobadas (≥5.0) o reprobadas (<5.0)
- Encontrar la materia con mejor y peor calificación
- Mostrar un resumen detallado y bien organizado

## Requisitos

- Python 3.x
- Ninguna librería externa requerida

## Cómo ejecutar

Abre una terminal en el directorio del proyecto y ejecuta:

```bash
python3 calculadora_promedios.py
```

O simplemente:

```bash
python calculadora_promedios.py
```

## Cómo usar

### Paso 1: Ingresar materias y calificaciones

Cuando inicie el programa, verá una pantalla de bienvenida. Luego deberá:

1. **Escribir el nombre de la materia**
   ```
   Nombre de la materia (o 'salir' para terminar): Matemáticas
   ```

2. **Ingresar la calificación (debe estar entre 0 y 10)**
   ```
   Calificación para Matemáticas (0-10): 8.5
   ```

3. **Decidir si continuar o ver el resumen**
   ```
   ✓ Matemáticas: 8.5 registrada
   
   ¿Desea agregar otra materia? (s/n): s
   ```
   - Escriba **'s'** o **'si'** para agregar otra materia
   - Escriba **'n'** o **'no'** para ver el resumen y finalizar

4. **Alternativa: Escribir 'salir'**
   ```
   Nombre de la materia (o 'salir' para terminar): salir
   ```

### Ejemplo de sesión interactiva

```
==================================================
CALCULADORA DE PROMEDIOS ESCOLARES
==================================================
Ingrese las materias y sus calificaciones (0-10)

Nombre de la materia (o 'salir' para terminar): Matemáticas
Calificación para Matemáticas (0-10): 8.5
✓ Matemáticas: 8.5 registrada

¿Desea agregar otra materia? (s/n): s

Nombre de la materia (o 'salir' para terminar): Español
Calificación para Español (0-10): 7.2
✓ Español: 7.2 registrada

¿Desea agregar otra materia? (s/n): s

Nombre de la materia (o 'salir' para terminar): Inglés
Calificación para Inglés (0-10): 9.0
✓ Inglés: 9.0 registrada

¿Desea agregar otra materia? (s/n): n
```

## Resumen de resultados

Después de ingresar todas las materias, el programa muestra un resumen con 4 secciones:

### 1. Lista de materias y calificaciones
Todas las materias con sus calificaciones ordenadas de entrada.

### 2. Promedio general
El promedio aritmético de todas las calificaciones.

### 3. Estado de materias
- **APROBADAS**: Materias con calificación ≥ 5.0
- **REPROBADAS**: Materias con calificación < 5.0

### 4. Calificaciones extremas
- **Mejor calificación**: Materia con el puntaje más alto
- **Peor calificación**: Materia con el puntaje más bajo

## Ejemplo de salida completa

```
==================================================
RESUMEN FINAL
==================================================

1. MATERIAS Y CALIFICACIONES:
--------------------------------------------------
   1. Matemáticas........................ 8.5
   2. Español............................ 7.2
   3. Inglés............................. 9.0
   4. Ciencias........................... 6.5
   5. Historia........................... 4.8

2. PROMEDIO GENERAL:
--------------------------------------------------
   Promedio: 7.20

3. ESTADO DE MATERIAS:
--------------------------------------------------
   APROBADAS:
      • Matemáticas: 8.5
      • Español: 7.2
      • Inglés: 9.0
      • Ciencias: 6.5

   REPROBADAS:
      • Historia: 4.8

4. CALIFICACIONES EXTREMAS:
--------------------------------------------------
   Mejor calificación: Inglés (9.0)
   Peor calificación:  Historia (4.8)

==================================================
```

## Validación de entrada

El programa valida automáticamente:

- **Nombres de materias**: No pueden estar vacíos
- **Calificaciones numéricas**: Deben ser números válidos
- **Rango de calificaciones**: Deben estar entre 0 y 10

Si ingresa un valor inválido, el programa le mostrará un mensaje de error y le permitirá reintentar:

```
Calificación para Física (0-10): 15
Error: La calificación debe estar entre 0 y 10.

Calificación para Física (0-10): nueve
Error: Por favor ingrese un número válido.

Calificación para Física (0-10): 9.5
✓ Física: 9.5 registrada
```

## Casos especiales

### Sin ingresar materias
Si escribe "salir" sin ingresar ninguna materia, el programa mostrará:

```
==================================================
RESUMEN FINAL
==================================================
No se ingresaron materias. El programa finalizará.
```

### Todas las materias aprobadas
El programa indicará que no hay materias reprobadas.

### Todas las materias reprobadas
El programa indicará que no hay materias aprobadas.

## Estructura del código

El programa utiliza **programación estructurada** con las siguientes funciones:

- `ingresar_calificaciones()`: Captura datos del usuario con validación
- `calcular_promedio(calificaciones)`: Calcula el promedio aritmético
- `determinar_estado(calificaciones, umbral=5.0)`: Separa aprobadas/reprobadas
- `encontrar_extremos(calificaciones)`: Identifica máximas y mínimas
- `mostrar_resumen(materias, calificaciones)`: Genera el reporte final
- `main()`: Orquesta el flujo del programa

## Notas técnicas

- Las calificaciones se almacenan como números decimales
- El umbral de aprobación es de **5.0** (puede modificarse en el código)
- El programa maneja correctamente decimales (ej: 7.5, 8.25, 9.0)
- No se requieren librerías externas
- Compatible con Python 3.x en Windows, macOS y Linux
