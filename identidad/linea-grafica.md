# El Camino — Línea gráfica

**Versión 2.0 · sistema visual transversal**

## Dirección
Editorial de alto contraste, inspirada en la estructura de los manuales de marca de la industria musical: títulos grandes, bloques de color y mucho espacio libre. Se conservan los colores de El Camino. No se copian logotipos, fotografías, patrones ni tipografías de terceros.

## Elementos
| Elemento | Regla |
|---|---|
| Riel | Filete vertical a la izquierda con nombre, versión y folio |
| Título | Barlow Condensed ExtraBold, mayúsculas, alineado a la izquierda |
| Texto | Inter Regular |
| Fondo | Bloques planos a página completa en portadas y aperturas; marfil en lectura |
| Acento | Una barra corta arriba, de un solo color por pieza |
| Tablas | Encabezado carbón, filetes horizontales, sin líneas verticales |
| Índice | Dos columnas separadas por filetes finos |

Los formularios de Word priorizan la impresión: fondo blanco, encabezados carbón y etiquetas sobre marfil.

## Color
Los valores están en [tokens.json](tokens.json). Arena y naranja no se usan para texto pequeño sobre marfil. El naranja nunca representa una etapa. Ningún estado se comunica solo con color.

## Formatos
| Pieza | Formato | Generador |
|---|---|---|
| Documento maestro, guías, certificado y sistema de marca | PDF con XeLaTeX | `scripts/pdf.py` |
| Presentación para dirección | PPTX | `scripts/entregables.py` |
| Bitácora | XLSX | `scripts/entregables.py` |
| Fichas que se llenan | DOCX | `scripts/entregables.py` |

## Madurez del arte
Concepto, borrador, en revisión, aprobado y producción. Un borrador no pasa a aprobado por aparecer en un PDF.
