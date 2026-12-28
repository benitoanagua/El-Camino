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
2. Ejecuta `.venv/bin/python scripts/maestro.py`.
3. Confirma ambos cambios. GitHub comprueba que coincidan y que no haya enlaces rotos.

## Dependencias e instalación

Todos los generadores se ejecutan con Python dentro de un entorno virtual. No se necesita TeX Live, XeLaTeX, Ghostscript, herramientas del sistema ni comandos de instalación del sistema operativo.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/maestro.py
.venv/bin/python scripts/maestro.py --check
.venv/bin/python scripts/pdf.py
.venv/bin/python scripts/entregables.py
```

## Generar los entregables

- `scripts/maestro.py`: genera y valida el documento maestro Markdown.
- `scripts/pdf.py`: genera el documento maestro, las guías, el certificado y el sistema de marca en PDF con ReportLab.
- `scripts/entregables.py`: genera la Bitácora XLSX, la presentación PPTX y siete fichas DOCX.

Los PDF conservan la paleta y las tipografías disponibles en `identidad/tokens.json` e `identidad/fuentes/`. El manual de marca se construye desde los siete capítulos Markdown de `marca/`. Los archivos se guardan en `salida/`; GitHub Actions publica los entregables como artefacto.

## Cuidados
- No guardar contraseñas, códigos de aprobación ni datos personales de clientes.
- No fabricar piezas antes de aprobar sus artes.
- Las carpetas se crean cuando hay contenido; nombres en minúsculas y sin tildes.
- Antes de agregar archivos `.psd`, `.ai` o `.tif`, ejecutar `git lfs install`.
