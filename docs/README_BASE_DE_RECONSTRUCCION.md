# UVM Diseño Lógico I — Reconstrucción técnica / Codex

## Estado
Material de auditoría, pliego, prompt y oráculo lógico abstracto. **No es proyecto terminado. No contiene archivo nativo Proteus ni evidencia física.**

## Iniciar en Ubuntu

```bash
unzip UVM_DISENO_LOGICO_CODEX_RECONSTRUCCION.zip
cd UVM_DISENO_LOGICO_CODEX_RECONSTRUCCION
python3 -m unittest discover -s 06_codigo_referencia -p 'test_*.py' -v
mkdir -p docs circuits site dist figures tests
# Si el repositorio es nuevo, y solo después de comprobar que no está en otro git:
git init -b main
git add .
git commit -m 'docs: preserve source anteproyecto and engineering audit baseline'
```

Luego abrir Codex en esta carpeta y pegar el contenido de `05_prompts/PROMPT_MAESTRO_CODEX.md`. En una sesión posterior, conectar un repositorio GitHub autorizado. No ejecutar `git push` sobre un remoto que no se haya verificado.

## Canon
- Anteproyecto original: `01_fuentes_originales/`.
- Matriz: `02_pliego/MATRIZ_TRAZABILIDAD.csv`.
- Contrato: `03_arquitectura/CONTRATO_FUNCIONAL.json`.
- Auditoría: `04_qa/AUDITORIA_HISTORICA.md`.
- Prompt: `05_prompts/PROMPT_MAESTRO_CODEX.md`.
- Modelo booleano: `06_codigo_referencia/`, utilidad de pruebas auxiliares sin fuerza probatoria electrónica.

## Notas
El HTML `uvm diseño logico-dispensador.html` que se adjuntó es una conversación guardada, no el código editorial, por eso no forma parte de la base. El ZIP editorial v2 sí figura como referencia rechazada para auditoría visual.

## Metodología académica y demostración del trabajo estudiantil

Antes de iniciar la edición del libro, revisar `04_qa/METODOLOGIA_APLICADA_CANONICA.md`. Este texto presenta la integración transversal de competencias de Ingeniería de la Computación: análisis de sistemas, modelado, programación de apoyo, publicación HTML/CSS, visualización y control de versiones. Debe convertirse en una sección real del libro, sin relatos de errores o revisiones fallidas. `BITACORA_EVOLUCION_Y_EVIDENCIAS.csv` es un recurso de control interno y no debe exportarse como capítulo. `FORMATO_REGISTRO_ENSAYOS.csv` sirve para registrar pruebas cuando se ejecuten. No confundir pruebas Python del modelo lógico con ensayos en Proteus o con un prototipo físico.
