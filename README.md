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

Se mantienen dos generadores porque producen materiales distintos:

- `scripts/entregables.py`: Bitácora XLSX, presentación PPTX y siete fichas DOCX.
- `scripts/pdf.py`: documento maestro, guías, certificado y sistema de marca en PDF. Este último usa composiciones vectoriales propias (TikZ), por lo que no es equivalente a convertir los DOCX o PPTX a PDF.

La generación PDF requiere XeLaTeX. En Arch Linux:

```bash
sudo pacman -S texlive-xetex texlive-latexextra texlive-pictures texlive-langspanish
```

Después, instala las dependencias Python y genera los archivos:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/maestro.py
.venv/bin/python scripts/pdf.py
.venv/bin/python scripts/entregables.py
```

Los archivos se guardan en `salida/`; GitHub Actions ejecuta las verificaciones y publica los entregables como artefacto. El contenido se edita en Markdown; el diseño PDF está en `latex/elcamino.sty`, `scripts/` e `identidad/tokens.json`.

## Cuidados
- No guardar contraseñas, códigos de aprobación ni datos personales de clientes.
- No fabricar piezas antes de aprobar sus artes.
- Las carpetas se crean cuando hay contenido; nombres en minúsculas y sin tildes.
- Antes de agregar archivos `.psd`, `.ai` o `.tif`, ejecutar `git lfs install`.
