WITH perspectivas AS (
    SELECT local AS equipo, goles_local AS gf, goles_visitante AS gc,
        goles_local IS NOT NULL AND goles_visitante IS NOT NULL AS jugado
    FROM partidos
    UNION ALL
    SELECT visitante AS equipo, goles_visitante AS gf, goles_local AS gc,
        goles_local IS NOT NULL AND goles_visitante IS NOT NULL AS jugado
    FROM partidos
)
SELECT equipo,
    SUM(CASE WHEN jugado THEN 1 ELSE 0 END) AS pj,
    SUM(CASE WHEN jugado AND gf > gc THEN 1 ELSE 0 END) AS pg,
    SUM(CASE WHEN jugado AND gf = gc THEN 1 ELSE 0 END) AS pe,
    SUM(CASE WHEN jugado AND gf < gc THEN 1 ELSE 0 END) AS pp,
    SUM(CASE WHEN jugado THEN gf ELSE 0 END) AS gf,
    SUM(CASE WHEN jugado THEN gc ELSE 0 END) AS gc,
    SUM(CASE WHEN jugado THEN gf - gc ELSE 0 END) AS dg,
    SUM(CASE WHEN jugado AND gf > gc THEN 3 WHEN jugado AND gf = gc THEN 1 ELSE 0 END) AS pts
FROM perspectivas
GROUP BY equipo
ORDER BY pts DESC, dg DESC, gf DESC, equipo ASC;
