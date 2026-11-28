# UVM — Diseño Lógico I: dispensadora automática de golosinas (2026-C)

**Repositorio Git de trabajo** para el proyecto final de Diseño Lógico I, Ingeniería de la Computación, Universidad Valle del Momboy. **Rama principal:** `main`.

## Alcance

El proyecto integra el anteproyecto de una dispensadora automática de ocho golosinas y su evolución hacia diseño lógico combinacional y secuencial, circuitos realizables, simulación Proteus, maqueta física, libro técnico editorial HTML/PDF, tríptico y defensa.

**Línea base del repositorio (commit de arranque):** fuentes recuperadas, pliego, documentación metodológica, contrato conceptual, prompt de Codex y pruebas de un modelo lógico abstracto. **No hay** archivo Proteus `.DSN` verificado, ensayos físicos ni resultados experimentales certificados. Ninguna imagen conceptual sustituye evidencias reales.

## Autores académicos

- Martin Morfe.°. — C.I. 8.263.711.
- Martin Alejandro Carballo — C.I. 30.539.018.

Caracas, noviembre de 2026.

> **Aviso de privacidad:** el repositorio remoto ya existe y es **público**. Los DOCX/PDF originales contienen cédulas. El paquete local incluye estos originales; revisa si autorizas publicar esos datos antes de ejecutar `git push`.

## Empezar en Ubuntu

Este paquete se entrega **con su historial Git ya inicializado**, por lo que NO se debe ejecutar `git init` de nuevo.

```bash
mkdir -p ~/projects
unzip UVM_DISENO_LOGICO_GIT_BASE_2026C.zip -d ~/projects
cd ~/projects/uvm-diseno-logico-dispensadora-2026c
bash scripts/preflight.sh
git status
git log -1 --oneline
codex
```

Codex debe abrirse **desde la raíz del repositorio**. Leerá `AGENTS.md`, que establece las restricciones esenciales. El prompt extenso está en `05_prompts/PROMPT_MAESTRO_CODEX.md`. Puedes pegarlo al iniciar la tarea en Codex.

## Estructura

| Ruta | Función |
| --- | --- |
| `01_fuentes_originales/` | Anteproyecto DOCX/PDF originales e íntegros; sin los productos editoriales rechazados |
| `02_pliego/` | Matriz de requisitos de la docente |
| `03_arquitectura/` | Contrato funcional y diagrama de arquitectura inicial |
| `04_qa/` | Metodología canónica, políticas de evidencia y controles internos |
| `05_prompts/` | Instrucciones rectoras de reconstrucción con Codex |
| `06_codigo_referencia/` | Modelo lógico Python y pruebas unitarias auxiliares |
| `circuits/` | Circuitos y especificaciones implementables (por desarrollar) |
| `figures/` | Esquemas SVG/ASCII y figuras editables (por desarrollar) |
| `site/` | Libro técnico editorial HTML/CSS (por desarrollar) |
| `tests/` | Pruebas del sistema, simulación y registro de evidencias (por desarrollar) |
| `dist/` | PDF final, tríptico y expediente de entrega (no disponible inicialmente) |
| `docs/` | Plan de ejecución, decisiones y trazabilidad |
| `scripts/` | Comprobaciones reproducibles y utilidades locales |

## Método de trabajo

1. **Congelar requisitos y verificar hojas de datos**, después desarrollar subsistemas electrónicos. No simplificar indebidamente el anteproyecto.
2. **Desarrollar tablas de verdad, ecuaciones, estados, pines y diagramas** que se puedan auditar; los JPEG son derivados de fuentes editables.
3. **Probar el circuito real en Proteus y después en hardware**, siempre que las herramientas y componentes estén disponibles; distinguir simulación comprobada y modelo abstracto.
4. **Maquetar el libro** con Arial 12, interlineado 1,15, A4 vertical, capítulos autónomos y contenido visual relevante. Incorporar metodología de integración de competencias de Ingeniería de la Computación.
5. Crear tríptico y materiales de defensa **derivados del mismo diseño verificado**.

**Puertas de calidad:** `docs/PLAN_DE_EJECUCION.md`; pruebas básicas: `bash scripts/preflight.sh`.

## Git / GitHub remoto ya creado

Repositorio remoto del usuario: `https://github.com/mmorfe-engineer/uvm-diseno-logico-dispensadora` (**público**). El Git local parte de `main`, con el primer commit y `origin` configurado; **no se ha publicado automáticamente**.

Desde Ubuntu, después de descomprimir y revisar los archivos:

```bash
cd ~/projects/uvm-diseno-logico-dispensadora-2026c
git log -1 --oneline
git status --short
git remote -v
bash scripts/preflight.sh
# SOLO tras decidir que el contenido es apto para publicación pública:
git push -u origin main
```

Si no deseas publicar las cédulas de los archivos originales, crea un remoto **privado** o prepara un historial Git público sin esos documentos **antes del primer push**. Borrar archivos después del push no retira los datos del historial.

En siguientes etapas, usar commits separados por objetivo (`feat(logic)`, `docs`, `test`, `design`) y nunca declarar validado Proteus o un equipo físico sin pruebas propias. Consulte `docs/ESTADO_GIT_GITHUB.md`.
