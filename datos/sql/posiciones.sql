WITH perspectivas AS (
    SELECT local AS equipo, goles_local AS favor, goles_visitante AS contra
    FROM partidos
    UNION ALL
    SELECT visitante AS equipo, goles_visitante AS favor, goles_local AS contra
    FROM partidos
), totales AS (
    SELECT equipo,
           COUNT(CASE WHEN favor IS NOT NULL AND contra IS NOT NULL THEN 1 END) AS jugados,
           SUM(CASE WHEN favor > contra THEN 3 WHEN favor = contra THEN 1 ELSE 0 END) AS puntos,
           SUM(CASE WHEN favor > contra THEN 1 ELSE 0 END) AS ganados,
           SUM(CASE WHEN favor = contra THEN 1 ELSE 0 END) AS empatados,
           SUM(CASE WHEN favor < contra THEN 1 ELSE 0 END) AS perdidos,
           SUM(CASE WHEN favor IS NOT NULL AND contra IS NOT NULL THEN favor ELSE 0 END) AS goles_favor,
           SUM(CASE WHEN favor IS NOT NULL AND contra IS NOT NULL THEN contra ELSE 0 END) AS goles_contra
    FROM perspectivas
    GROUP BY equipo
)
SELECT equipo AS equipo, COALESCE(puntos, 0) AS puntos, COALESCE(jugados, 0) AS jugados,
       COALESCE(ganados, 0) AS ganados, COALESCE(empatados, 0) AS empatados,
       COALESCE(perdidos, 0) AS perdidos, COALESCE(goles_favor, 0) AS goles_favor,
       COALESCE(goles_contra, 0) AS goles_contra,
       COALESCE(goles_favor, 0) - COALESCE(goles_contra, 0) AS diferencia
FROM totales
ORDER BY puntos DESC, diferencia DESC, goles_favor DESC, equipo ASC;
