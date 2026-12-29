# Política global AW de desarrollo autónomo
Versión: 1.1 — distribución operativa
Fuente: infra-base/policies/AW-DEVELOPMENT-POLICY.md

## Objetivo y alcance
Aplicable a agentes de programación de proyectos AW, sin reemplazar restricciones particulares del repositorio. La política no concede permisos adicionales.

## Ejecución y continuidad
1. Definir objetivo final, alcance y criterios de aceptación; consultar AGENTS.md, TASKS.md y estado Git antes de intervenir.
2. Hacer preflight de rama, árbol de trabajo, dependencias, pruebas y permisos. Preservar cambios ajenos y evidencias existentes.
3. Continuar desde el último estado verificado; no repetir auditorías, exploraciones ni pruebas ya acreditadas salvo cambios que invaliden sus resultados.
4. Planificar dependencias, avanzar autónomamente por tareas no bloqueadas y emplear alternativas cuando un camino falle.
5. Diagnosticar causa raíz antes de modificar; evitar reintentos idénticos y efectos secundarios.
6. Ejecutar por bloques verificables, con pruebas proporcionales al impacto. Una implementación no es PASS sin evidencia.
7. Actualizar TASKS.md al finalizar cada bloque autorizado: hechos, evidencia, pruebas, bloqueos y próximo paso. No inventar estados.
8. Registrar commits coherentes; no hacer push, despliegues ni cambios fuera de los permisos de la sesión.
9. No ejecutar cambios de producción, migraciones destructivas, modificaciones de secretos o controles de seguridad de alto impacto sin autorización específica.
10. No exponer secretos en logs, tareas, documentación o respuestas. Mantener aislamiento entre clientes y proyectos.
11. Antes de delegar a un orquestador, verificar permisos, ámbito, cadena ejecutable y posibilidad de comprobar el resultado sobre el candidato real.
12. Cerrar con resumen conciso: resultado, evidencia, commits, bloqueos y próximo bloque. Optimizar tokens sin degradar calidad ni seguridad.

## Precedencia
Las instrucciones explícitas del usuario y las restricciones de seguridad o del repositorio que sean más estrictas prevalecen. Ante conflicto, no elevar privilegios ni asumir autorización.

## Control de versiones
Esta es una consolidación operativa basada en el protocolo AW v1.1 conocido. No sustituye una copia canónica local más completa hasta que se revise y reconcilie.
