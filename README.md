# EL CAMINO
Programa de desarrollo, reconocimiento y transferencia de conocimiento de Mamaya Tech.

> Este es el camino.

**Estado del proyecto: PAUSADO — 30 de diciembre de 2026.** La propuesta organizacional y el sistema de identidad continúan pendientes de aprobación. La dirección de iconografía ya tiene una orientación definida —Cyberpunk × Anime RPG, tipo sticker coleccionable—, pero las 16 ilustraciones finales todavía no están creadas ni incorporadas al repositorio.

**Punto de reanudación:** [PAUSA_REANUDACION.md](PAUSA_REANUDACION.md). Allí se registran las decisiones congeladas, las palabras de cada insignia, el formato de entrega y el siguiente paso recomendado.

Para leer todo junto: [documento maestro](DOCUMENTO_MAESTRO.md) (generado).

| Carpeta | Contenido |
|---|---|
| [programa](programa/) | Fuente única de las reglas |
| [plantillas](plantillas/) | Fichas y Bitácora |
| [identidad](identidad/README.md) | Marca, iconografía, línea gráfica y recursos |
| [comunicacion](comunicacion/ceremonia.md) | Ceremonia y [frases](comunicacion/frases.md) |
| [implementacion](implementacion/plan.md) | Plan, indicadores, [presupuesto](implementacion/presupuesto.md) y [aprobaciones](implementacion/aprobaciones.md) |

El estado de cada entregable está en [entregables.md](entregables.md). Las decisiones formales se registran en [Aprobaciones](implementacion/aprobaciones.md).

## Cómo cambiar algo
1. Edita el archivo fuente correspondiente; no edites manualmente el documento maestro.
2. Ejecuta `.venv/bin/python scripts/maestro.py` cuando cambien fuentes de `programa/` o `implementacion/`.
3. Confirma que los documentos, enlaces y colores sigan sincronizados.

## Dependencias e instalación

Los generadores documentales se ejecutan con Python dentro de un entorno virtual. No se necesita TeX Live, XeLaTeX, Ghostscript ni herramientas de sistema.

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
- `scripts/pdf.py`: genera documentos y manuales en PDF.
- `scripts/entregables.py`: genera Bitácora XLSX, presentación PPTX y fichas DOCX.

Los PDF conservan la paleta y las tipografías disponibles en `identidad/tokens.json` e `identidad/fuentes/`. El manual de marca se construye desde los siete capítulos Markdown de `marca/`.

## Cuidados
- No guardar contraseñas, códigos de aprobación ni datos personales de clientes.
- No fabricar piezas antes de aprobar sus artes.
- Los activos visuales de marca e iconografía se trabajan y entregan exclusivamente en PNG; no crear ni entregar SVG.
- Conservar el archivo original de Mamaya Tech sin modificaciones.
- No usar personajes, logotipos ni elementos identificables de franquicias existentes.
