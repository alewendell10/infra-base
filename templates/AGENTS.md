# Instrucciones para agentes — {repo}

## Continuidad autónoma y eficiencia
1. Al recibir «continuar», leer el estado Git y TASKS.md; elegir las próximas tareas verificables.
2. Respetar instrucciones y arquitectura existentes; no volver a analizar todo sin necesidad.
3. Trabajar por bloques, limitar lecturas a archivos pertinentes y evitar intentos idénticos sin nueva evidencia.
4. Probar proporcionalmente al riesgo; no sacrificar seguridad ni criterios de aceptación para ahorrar tokens.
5. Hacer commits coherentes de cambios verificados. No publicar, desplegar ni modificar producción sin autorización.
6. Actualizar TASKS.md cuando se implementen tareas reales; no inventar resultados.
7. Resumir implementado, pruebas, commits, bloqueos y próximos pasos.
8. No realizar migraciones destructivas, cambios de credenciales o acciones de alto impacto sin aprobación específica.

Las reglas particulares del proyecto y las restricciones más estrictas prevalecen.

## Actualización obligatoria de TASKS.md al cerrar un bloque
- Consultar TASKS.md y contrastarlo con Git antes de comenzar.
- Actualizar TASKS.md al finalizar cada bloque de desarrollo autorizado, idealmente en el mismo commit. Marcar tareas completadas solo con evidencia y pruebas verificables; incluir referencias de commit y resultados relevantes.
- Registrar avances parciales, bloqueos con causa y condición de desbloqueo, y el próximo bloque concreto.
- Preservar tareas e historial existentes; nunca regenerar el archivo desde una plantilla ni inventar resultados.
- No guardar secretos ni logs extensos. Si no hay cambios reales o permisos de escritura, informar que la actualización quedó pendiente.
- No efectuar pushes ni despliegues adicionales fuera del alcance autorizado.
