# Tabla de posiciones

**Módulo:** datos
**Estado:** borrador

## Problema
El módulo no permite consultar la clasificación acumulada del torneo a partir de sus partidos.

## Decisiones
- Se consideran equipos de todos los partidos, aunque aún no hayan jugado.
- Solo cuentan partidos con ambos goles cargados; puntos 3/1/0.
- Orden: puntos, diferencia, goles a favor descendentes y equipo ascendente.
- La función devuelve equipo, puntos, jugados, ganados, empatados, perdidos, goles a favor, goles en contra y diferencia; salida de consola legible.
- Se conserva la función goles por fecha y su salida original en consola; la tabla se agrega sin romper funcionalidades anteriores.
- Los tests originales permanecen intactos y deben continuar pasando; en el cierre se ejecutan todos los tests del módulo, incluidos los originales.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | seguidor del torneo | consultar la tabla de posiciones | conocer la clasificación actual |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | partidos completos con victorias, empates y derrotas | se calcula la tabla | cada equipo muestra estadísticas correctas y queda ordenado por los desempates definidos |
| CA-2 | HU-1 | equipos en partidos pendientes o parciales | se calcula la tabla | se incluyen con cero si no jugaron y se ignoran los goles incompletos |
| CA-3 | HU-1 | datos del CSV | se ejecuta `python liga.py` | se imprime la tabla con encabezados y orden definido |

## Fuera de alcance
- Modificar el CSV o agregar criterios de desempate distintos.
