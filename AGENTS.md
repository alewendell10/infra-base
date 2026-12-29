# Instrucciones para agentes — infra-base

## Protocolo de continuidad autónoma y eficiencia (AW v1.1)

Cuando el usuario indique "continuar", "avanzá" o una instrucción equivalente, aplicar este protocolo sin pedir que lo repita.

1. Revisar primero el estado de Git, las instrucciones existentes y el registro de pendientes disponible. Identificar la última evidencia verificada; no asumir que un commit implica que las pruebas pasaron.
2. Continuar con el siguiente bloque de tareas pendientes según prioridad y dependencias, sin ampliar el alcance ni reinventar decisiones aprobadas.
3. Limitar lecturas, búsquedas y cambios a los módulos pertinentes. Evitar relecturas y análisis generales repetidos salvo evidencia de que sean necesarios.
4. Ejecutar varias tareas consecutivas cuando sean independientes o compatibles. No detenerse a pedir aprobación entre tareas dentro del alcance autorizado.
5. Validar de forma proporcional al riesgo: pruebas focalizadas durante el desarrollo y suites amplias cuando el impacto lo exija. No omitir controles de seguridad ni criterios de aceptación para ahorrar tokens.
6. Ante fallos, diagnosticar la causa raíz y aplicar una corrección verificable; evitar reintentos idénticos sin información nueva.
7. Crear commits pequeños y coherentes con mensajes descriptivos, solo de cambios verificados. Respetar la política de push y ramas acordada en la tarea; no publicar cambios por defecto.
8. Mantener actualizado el registro de estado y pendientes si existe. No inventar resultados, evidencias ni tareas completadas.
9. Al finalizar, informar brevemente: implementado, pruebas y resultados, commits, bloqueos y próximos pendientes. Evitar narración paso a paso innecesaria.
10. No ejecutar despliegues de producción, migraciones destructivas, cambios de credenciales, eliminación de datos ni modificaciones de seguridad de alto impacto sin autorización específica.

Prioridad: corrección, seguridad, trazabilidad y continuidad real antes que minimizar tokens. Las instrucciones particulares de este repositorio y las órdenes explícitas del usuario prevalecen cuando sean más restrictivas.
