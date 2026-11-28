# QA editorial y diagramas (no negociable)

- A4 vertical (210 x 297 mm); cuerpo Arial 12 pt, interlineado 1.15. Estilos de títulos diferenciados y consistentes.
- Diseño editorial tipo revista tecnológica; no documento Word disfrazado. Páginas de apertura con foto temática pertinente, ilustraciones de máquina, paneles, integrados y circuitos. No duplicación de fotografías sin propósito explícito.
- Portada, índice, introducción, objetivos y bibliografía arrancan en páginas independientes; cada capítulo principal inicia en página nueva.
- Imágenes académicas: número, título, nota técnica de ~100 palabras para diagramas centrales, referencias/cita y estado de evidencia. Escalas, conexiones, polaridades y procedencia verificables.
- Diagramas fuente `.dot` o `.svg` + imagen raster derivada + respaldo ASCII concordante 1:1. No dibujar letras/conexiones con un modelo generativo si no se puede verificar su precisión.
- Pruebas automatizadas: enlaces de medios resuelven; imágenes no se cortan; no se desbordan textos; tablas no cortadas; encabezados/saltos de página correctos; sin páginas vacías.
- Exportación visual: generar miniaturas y páginas individuales en navegador (Playwright/Puppeteer si instalado), inspeccionar a 100% cada figura y al menos todas las páginas en mosaico. No declarar QA visual sin revisión.
- Fotografía/imagen generada debe rotularse como `Ilustración conceptual`; fotografías reales solo si existen.
