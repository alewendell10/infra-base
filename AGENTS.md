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

## Actualización obligatoria de TASKS.md al cerrar un bloque

- Antes de implementar, consultar TASKS.md y contrastarlo con el estado real de Git y el código; las tareas del archivo son planificación, no prueba de ejecución.
- Al finalizar cada bloque de desarrollo, actualizar TASKS.md en el mismo commit del bloque o en un commit documental inmediatamente posterior. Marcar [x] solo si existen pruebas o evidencia verificable; registrar referencia a commit y resultado de validación cuando corresponda.
- Para tareas parciales, conservar [ ] y describir el avance y siguiente acción. Para bloqueos, indicar causa, evidencia y condición para desbloquear.
- Registrar un breve resumen de continuidad: último bloque, verificación, próximo bloque concreto y dependencias, sin copiar logs extensos ni secretos.
- Preservar el historial útil y las tareas existentes; no regenerar ni sobrescribir TASKS.md a partir de una plantilla.
- Si el bloque no produjo cambios reales o no hay permisos de escritura, no simular actualizaciones: informar explícitamente que TASKS.md sigue pendiente.
- No hacer commits ni pushes adicionales fuera de los permisos autorizados para la sesión. No convertir la actualización documental en permiso para despliegues o cambios de producción.

## Política global compartida
Aplicar la política AW v1.1 en `policies/AW-DEVELOPMENT-POLICY.md` de este repositorio. La copia central de referencia está en `alewendell10/infra-base/policies/AW-DEVELOPMENT-POLICY.md`. Si una copia local difiere de la central, no actualizarla silenciosamente ni ignorar reglas más restrictivas; informar la divergencia.
