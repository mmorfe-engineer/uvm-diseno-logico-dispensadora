# Estado de Git y vínculo con GitHub

- Nombre local del proyecto: `uvm-diseno-logico-dispensadora-2026c`.
- Nombre de GitHub: `mmorfe-engineer/uvm-diseno-logico-dispensadora`.
- URL: https://github.com/mmorfe-engineer/uvm-diseno-logico-dispensadora
- Rama: `main`.
- `origin`: `https://github.com/mmorfe-engineer/uvm-diseno-logico-dispensadora.git`.
- El ZIP incluye `.git/`, primer commit de la línea base y rutas del remoto. No ejecutar `git init` nuevamente.
- El remoto fue comprobado como **público** y vacío al preparar este paquete.
- El entorno de preparación no puede resolver `github.com` por DNS y no se ha podido realizar `git push`.
- El anteproyecto PDF y DOCX incluyen cédulas. Un push a remoto público las expondría también en todo el historial; se debe decidir expresamente si publicar esos originales.
- El commit inicial **no** certifica simulación Proteus ni maqueta física. Solo establece fuente, requisitos, modelo lógico abstracto y metodología de trabajo.

## Primer uso en Ubuntu

```bash
unzip UVM_DISENO_LOGICO_GIT_BASE_2026C.zip -d ~/projects
cd ~/projects/uvm-diseno-logico-dispensadora-2026c
bash scripts/preflight.sh
git status
git log -1 --oneline
git remote -v
```

## Publicación opcional, después de revisar privacidad

```bash
git push -u origin main
```

No publicar ni ejecutar un push si todavía hay información identificativa que deba permanecer privada. Si GitHub pide autenticación, utilizar el inicio de sesión del cliente Git/GitHub de Ubuntu (no incluir tokens en archivos del repositorio).
