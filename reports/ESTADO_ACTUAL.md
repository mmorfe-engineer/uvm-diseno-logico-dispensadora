# Estado actual · Diseño Lógico I

## Reporte de ejecución n.º 1

Fase activa: auditoría y arquitectura. Base local: 544cc88 en main. El director leyó el pliego, la metodología, el contrato y las siete páginas del anteproyecto, y revisó los tres recursos de imagen del DOCX. Se verificaron los dos SHA-256 y pasaron las cuatro pruebas heredadas.

El anexo conecta directamente el código del selector al decodificador. Si cambia una tecla durante el giro podría cambiar también el canal energizado. El diseño debe retener tres bits antes de aplicar potencia.

Avance estimado del conjunto: 5 %. Siguen el detalle eléctrico, modelo y pruebas, libro, tríptico, defensa y auditoría de entrega. Las fuentes originales y el historial son de uso local. Proteus y el equipo físico requieren evidencia independiente.

## Reporte de ejecución n.º 2

Fase activa: ingeniería TTL y pruebas funcionales. Se decidió separar A y R con un período de guarda y temporizador a 256 períodos. Modelo: 13 pruebas nuevas y cuatro tablas. Fotografía: cinco imágenes con fichas de origen. Siguen la auditoría de patillas, la maquetación y la distribución sin datos de estudiantes. Avance estimado: 30 %. Último commit previo al hito: a21d9bd.

## Reporte de ejecución n.º 3

Fase activa: Consolidación integral, publicación editorial y autoauditoría (Fases 1 a 7 completadas).

1. Ingeniería electrónica y cátedra: Rediseño canónico de 7 bloques con retención síncrona R2..R0 (CD74HCT273 + CD74HCT157), temporizador de seguridad a 256 ciclos (2x 74LS163A), multiplexado de existencias D0..D7 (74LS151), codificador de prioridad (74LS148 + inversores) y etapa de potencia con 8x MOSFETs IRLZ44N y diodos flyback 1N4007.
2. Modelado y pruebas: 24 pruebas unitarias aprobadas (4 del modelo de referencia, 13 de lógica combinacional y transacciones FSM, y 7 de la netlist física con 209 piezas y 858 terminales). 65.536 combinaciones de botones y stock evaluadas. Ensayo de estrés determinista de 2.048 flancos sin colisiones. Traza digital VCD generada (netlist.vcd).
3. Producción gráfica: 9 figuras técnicas vectoriales SVG, sus equivalentes exactos en esquemáticos ASCII y rasterizaciones PNG de alta definición generadas en `figures/catedra/`.
4. Libro técnico: Estructurado en HTML/CSS editorial (A4 portrait, Arial 12pt, interlineado 1.15) y compilado a PDF de 26 páginas (`dist/libro_tecnico.pdf`). Portada institucional completa y edición pública anonimizada (`dist/libro_publico.pdf`) sin datos personales.
5. Tríptico digital: Publicación de 6 paneles en 2 páginas A4 apaisadas (`dist/triptico.pdf`).
6. Recursos de defensa: Guion de video (`defensa/GUION_VIDEO.md`), protocolo de defensa (`defensa/GUION_DEFENSA.md`) y banco de 8 preguntas técnicas y respuestas para el jurado (`defensa/BANCO_PREGUNTAS_JURADO.md`).
7. Autoauditoría: Script maestro `scripts/qa_all.sh` ejecutado con éxito total. Hojas de contacto generadas para inspección visual de las 26 páginas del libro y 2 del tríptico.

Avance estimado del proyecto: 95 % (el 5 % restante corresponde exclusivamente a la defensa presencial/chat ante el jurado y la verificación sobre maqueta física cuando la cátedra disponga el hardware).
