# Revisión: Tabla de posiciones

- HU-1: cumplida por `test_hu1_muestra_clasificacion_calculada_desde_csv`; también existe `test_el_script_corre_de_punta_a_punta`, por lo que hay dos E2E y se incumple el estándar de uno por tarea.
- CA-1: cumplido por `test_ca1_calcula_estadisticas_y_puntos`.
- CA-2: cumplido por `test_ca2_ignora_partidos_incompletos_y_conserva_sus_equipos`.
- CA-3: cumplido por `test_ca3_ordena_por_puntos_diferencia_goles_goles_a_favor_y_nombre`; falta un caso que fuerce el desempate alfabético tras igualar puntos, DG y GF.
- CA-4: cumplido por `test_ca4_muestra_posiciones_y_conserva_goles_por_fecha`.
- T3 figura antes de T4; la prueba manual está documentada. Las tareas están marcadas, aunque T4 dice un E2E y hay dos.
- No se identifica código que exista solo para hacer pasar tests ni cambios funcionales fuera del alcance. El README aún describe el pedido como incompleto, pero documenta la función y cómo probarla.
## Comentarios para la clase

### Adaptación del agente

Se utilizó OpenAI Codex como agente de código, adaptando las skills originales de Claude Code sin alterar las etapas ni las restricciones del flujo SDD.

### Experiencia durante el desarrollo

En el primer intento se detectaron contradicciones entre los resultados esperados de las pruebas y la especificación aprobada. Se autorizó incorrectamente una modificación del test CA-2, por lo que se decidió detener el desarrollo, archivar el intento y reiniciar el flujo desde un estado limpio.

El primer intento se conserva en la rama `archivo/primer-intento-sdd`, como evidencia del proceso de aprendizaje.

En el segundo intento se incorporó la validación independiente de los resultados esperados antes de escribir las pruebas. Se observaron cuatro tests en rojo, cinco unitarios en verde y posteriormente siete pruebas superadas en total, sin modificaciones de tests para hacerlos pasar observadas durante este segundo intento.

### Observaciones sobre la revisión

- Los dos E2E corresponden a una prueba original del repositorio y una nueva para HU-1.
- Se reconoce la falta de cobertura específica del desempate alfabético como oportunidad de mejora.
- La descripción inicial del README podría actualizarse para reflejar el estado implementado.
- Se superó el tiempo de ejecución previsto por la skill debido a los ajustes, verificaciones y dificultades del entorno.

### Aprendizaje

El ejercicio permitió comprender la importancia de las especificaciones aprobadas, la validación independiente de las pruebas, la supervisión humana y el agente revisor.

Un agente puede producir código funcional y, aun así, cometer errores de interpretación o incumplir estándares. El Harness Engineering permite establecer mecanismos para detectar y controlar esos problemas.

El objetivo no es únicamente conseguir tests en verde, sino construir software verificable mediante un proceso disciplinado.