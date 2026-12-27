# EL CAMINO
Programa de desarrollo, reconocimiento y transferencia de conocimiento de Mamaya Tech.

> Este es el camino.

**Estado:** versión 3.3, propuesta de programa. Todas las definiciones operativas, de gobierno y de implementación siguen sujetas a aprobación. La línea gráfica es la excepción: su base visual está casi definitiva y se utiliza como referencia de diseño, pendiente de validaciones de aplicación y producción.

Para leer todo junto: [documento maestro](DOCUMENTO_MAESTRO.md) (generado).

| Carpeta | Contenido |
|---|---|
| [programa](programa/) | Fuente única de las reglas |
| [plantillas](plantillas/) | Fichas y Bitácora |
| [identidad](identidad/README.md) | Marca, iconografía, línea gráfica y recursos vectoriales |
| [comunicacion](comunicacion/ceremonia.md) | Ceremonia y [frases](comunicacion/frases.md) |
| [implementacion](implementacion/plan.md) | Plan, indicadores, [presupuesto](implementacion/presupuesto.md) y [aprobaciones](implementacion/aprobaciones.md) |

El estado de cada entregable está en [entregables.md](entregables.md). Las decisiones formales se registran en [Aprobaciones](implementacion/aprobaciones.md).

## Cómo cambiar algo
1. Edita el archivo en `programa/` o `implementacion/`, nunca el documento maestro.
2. Ejecuta `python3 scripts/maestro.py`.
3. Confirma ambos cambios. GitHub comprueba que coincidan y que no haya enlaces rotos.

## Generar los entregables
Los PDF usan XeLaTeX. En Arch: `sudo pacman -S texlive-xetex texlive-latexextra texlive-pictures texlive-langspanish`.

```
pip install -r requirements.txt
python3 scripts/pdf.py          # documento maestro, guías, certificado y sistema de marca
python3 scripts/entregables.py  # fichas .docx, Bitácora .xlsx y presentación .pptx
```

Todo queda en `salida/` y GitHub Actions lo publica como artefacto. El contenido se edita en Markdown; el diseño está en `latex/elcamino.sty`, `scripts/` e `identidad/tokens.json`.

## Cuidados
- No guardar contraseñas, códigos de aprobación ni datos personales de clientes.
- No fabricar piezas antes de aprobar sus artes.
- Las carpetas se crean cuando hay contenido; nombres en minúsculas y sin tildes.
- Antes de agregar archivos `.psd`, `.ai` o `.tif`, ejecutar `git lfs install`.
