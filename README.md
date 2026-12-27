# EL CAMINO
Programa de desarrollo, reconocimiento y transferencia de conocimiento de Mamaya Tech.

> Este es el camino.

**Estado:** versión 3.2, propuesta para aprobación. Cantidades, metas y plazos se calibran en el piloto.

Para leer todo junto: [documento maestro](DOCUMENTO_MAESTRO.md) (generado).

| Carpeta | Contenido |
|---|---|
| [programa](programa/) | Fuente única de las reglas |
| [plantillas](plantillas/) | Fichas y Bitácora |
| [identidad](identidad/README.md) | Marca, iconografía, línea gráfica y recursos vectoriales |
| [comunicacion](comunicacion/ceremonia.md) | Ceremonia y [frases](comunicacion/frases.md) |
| [implementacion](implementacion/plan.md) | Plan, indicadores, [presupuesto](implementacion/presupuesto.md) y [aprobaciones](implementacion/aprobaciones.md) |

El estado de cada entregable está en [entregables.md](entregables.md).

## Cómo cambiar algo
1. Edita el archivo en `programa/` o `implementacion/`, nunca el documento maestro.
2. Ejecuta `python3 scripts/maestro.py`.
3. Confirma ambos cambios. GitHub comprueba que coincidan y que no haya enlaces rotos.

## Generar PDF
`pip install -r requirements.txt && python3 scripts/pdf.py` crea en `salida/` el sistema de marca y el documento maestro. GitHub Actions también los publica como artefacto de cada ejecución.

El arte que falta está en [pendientes](identidad/iconos/pendientes.md). La línea gráfica transversal está en [Editorial Journey](identidad/linea-grafica.md), con tokens en `identidad/tokens.json` y recursos SVG en `identidad/recursos/`.

El sistema de marca se escribe en `marca/`, un archivo por parte. Se edita el texto y se vuelve a ejecutar el script; no necesita IA ni internet tras instalar las dependencias.

`python3 scripts/entregables.py` crea la Bitácora en Excel y la presentación para dirección (`comunicacion/presentacion-direccion.md`).

## Cuidados
- No guardar contraseñas, códigos de aprobación ni datos personales de clientes.
- No fabricar piezas antes de aprobar sus artes.
- Las carpetas se crean cuando hay contenido; nombres en minúsculas y sin tildes.
- Antes de agregar archivos `.psd`, `.ai` o `.tif`, ejecutar `git lfs install`.
