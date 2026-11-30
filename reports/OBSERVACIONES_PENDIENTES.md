# Informe de Observaciones y Requisitos Pendientes
**Universidad Valle del Momboy — Escuela de Ingeniería de la Computación**  
**Cátedra:** Diseño Lógico I (2026-C)  
**Proyecto:** Dispensadora automática de ocho golosinas  
**Fecha de Emisión:** 30 de noviembre de 2026  

---

## 1. Declaración de Principios de Integridad

Conforme al mandato rector:
> **"La no ejecución de una simulación, prueba física o video deberá declararse como pendiente, nunca como cumplimiento. Primero la verdad técnica. Después la pertinencia académica. Finalmente, la excelencia editorial."**

Este informe audita con total transparencia los elementos que quedan formalmente abiertos, clasificándolos según su causa técnica o decisión directiva.

---

## 2. Registro de Requisitos Pendientes y Limitaciones

### Item 1: Simulación Nativa Proteus (.DSN) y Capturas Gráficas
- **Estado:** NO DISPONIBLE EN EL ENTORNO LOCAL.
- **Causa Técnica:** El entorno de trabajo es una estación Linux x86_64 sin interfaz gráfica de usuario ni emulación Wine/Proteus instalada (`scripts/detectar_proteus.py` arrojó ausencia de binarios).
- **Acción Realizada en Fases A-C:** Se redactó la guía exhaustiva de reproducción en Proteus con la asignación de pines, lista de modelos interactivos y parámetros del simulador digital.
- **Acción Pendiente para el Estudiante:** Abrir Proteus ISIS en un computador con Windows, montar el esquema según la guía de `docs/BORRADOR_ACADEMICO_DISENO_LOGICO.md` (Sección 12), ejecutar la simulación interactiva y exportar las capturas gráficas de los oscilogramas.

### Item 2: Construcción Física Efectiva de la Maqueta
- **Estado:** PENDIENTE (POSTERGADO POR DECISIÓN EXPRESA DEL USUARIO).
- **Causa:** El usuario ordenó explícitamente: *"La construcción física efectiva se evaluará al final... No inventes una maqueta terminada... Si la alternativa resulta viable con los materiales y herramientas existentes, el usuario decidirá si la fabrica"*.
- **Acción Realizada en Fases A-C:** Se desarrolló el anteproyecto constructivo doméstico completo en `reports/VIABILIDAD_PROTOTIPO_DOMESTICO.md` con planos, dimensiones, tolva de gravedad, despiece de cartón y análisis honesto de viabilidad de actuadores.
- **Acción Pendiente:** Decisión final del estudiante sobre la fabricación física antes del cierre del semestre.

### Item 3: Publicación Editorial Definitiva y Tríptico (Fase D)
- **Estado:** PENDIENTE DE APROBACIÓN EXPRESA DEL USUARIO.
- **Causa:** Regla rectora de la adenda: *"Queda prohibido producir la versión editorial definitiva antes de aprobar el contenido académico y técnico"*.
- **Acción Realizada en Fases A-C:** Se preparó el borrador académico riguroso en Markdown (`docs/BORRADOR_ACADEMICO_DISENO_LOGICO.md`) y la matriz de correspondencia académica.
- **Acción Pendiente:** Recibir el visto bueno formal del usuario para iniciar la maquetación en HTML/PDF y el tríptico de 6 paneles.

### Item 4: Producción y Edición del Video Explicativo (Fase E)
- **Estado:** PENDIENTE.
- **Causa:** El video debe mostrar la simulación en funcionamiento o la maqueta construida; por ende, depende de las fases previas y de la aprobación del guion técnico.
- **Acción Realizada en Fases A-C:** Se elaboró la escaleta técnica y el guion pedagógico en `reports/MANIFIESTO_DE_ENTREGA.md`.
- **Acción Pendiente:** Grabación de pantalla con voz en off demostrando el circuito lógico.

### Item 5: Fecha y Modalidad Definitiva de la Defensa (Foro-Chat)
- **Estado:** PENDIENTE DE CONFIRMACIÓN POR LA DOCENTE.
- **Causa:** La plataforma Moodle presentó fechas con discrepancia (noviembre 2026 vs registros de prueba en abril). La fecha oficial del pliego es 30 de noviembre de 2026, 23:00 Caracas.
- **Acción Realizada en Fases A-C:** Se preparó el banco completo de 20 preguntas y respuestas críticas para la defensa en foro-chat (`reports/MANIFIESTO_DE_ENTREGA.md`).

---

## 3. Matriz de Mitigación y Plan de Acción de Cierre

| Requisito Pendiente | Responsable | Entorno Requerido | Plazo Estimado | Plan de Contingencia / Evidencia Sustituta |
|---|---|---|---|---|
| Simulación Proteus | Estudiante | PC Windows con Proteus 8+ | 45 minutos | Se entrega simulación Python determinista con 100% de cobertura y tablas de minitérminos. |
| Maqueta Física | Estudiante | Hogar / Taller doméstico | 3 a 4 horas (si se aprueba) | Se entrega anteproyecto con planos de despiece, cálculos de gravedad y lista de materiales reciclables. |
| Edición Editorial (Fase D) | Asistente / Estudiante | Entorno local (HTML/CSS/Typst) | Inmediato tras visto bueno | Borrador académico completo en Markdown ya verificado técnicamente. |
| Video Explicativo | Estudiante | Grabador de pantalla / Celular | 30 minutos | Guion técnico detallado paso a paso con duración estimada de 5 minutos. |
