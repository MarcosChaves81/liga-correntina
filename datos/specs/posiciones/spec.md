# Tabla de posiciones

**Módulo:** datos  
**Estado:** implementada

## Problema
El módulo permite consultar goles por fecha, pero no ofrece una clasificación de los equipos del torneo. Se necesita calcular y mostrar posiciones usando los partidos de `data/partidos.csv`.

## Decisiones

- Un partido cuenta como jugado solo si ambos goles están cargados; los pendientes o incompletos no aportan estadísticas.
- Se incluyen todos los equipos del CSV, incluso si no tienen partidos jugados.
- Puntaje: 3 por victoria, 1 por empate y 0 por derrota.
- Columnas: equipo, PJ, PG, PE, PP, GF, GC, DG y puntos.
- Orden: puntos DESC, diferencia de goles DESC, goles a favor DESC y nombre ASC, sin excepciones.
- `python liga.py` imprime una tabla legible en consola.
- Se conserva `goles_por_fecha` y su test existente.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | seguidor del torneo | consultar la tabla de posiciones | conocer el rendimiento y orden de los equipos |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | partidos jugados con goles cargados | se calcula la clasificación | cada equipo tiene PJ, PG, PE, PP, GF, GC, DG y puntos correctos con el puntaje definido |
| CA-2 | HU-1 | partidos pendientes o incompletos y sus equipos en el CSV | se calcula la clasificación | esos partidos no aportan estadísticas y todos sus equipos aparecen, aun con valores en cero |
| CA-3 | HU-1 | equipos con estadísticas calculadas | se ordena la clasificación | se aplica exactamente el orden por puntos DESC, DG DESC, GF DESC y nombre ASC |
| CA-4 | HU-1 | clasificación disponible | se ejecuta `python liga.py` | se imprime una tabla legible con las columnas especificadas |

## Fuera de alcance
- Cambiar los datos originales o agregar estadísticas distintas de las especificadas.
