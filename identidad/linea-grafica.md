# El Camino — Línea gráfica

**Versión 2.0 · base visual consolidada, casi definitiva**

## Estado
Esta es la referencia visual principal de El Camino. Se considera casi definitiva para orientar el trabajo de identidad, documentos y piezas digitales. No se reabre la dirección general por preferencias aisladas: los cambios deben justificarse con una prueba de uso, legibilidad, accesibilidad o reproducción.

La condición casi definitiva aplica al lenguaje gráfico, no al logotipo vectorial, las 16 ilustraciones maestras, los diseños de objetos físicos ni a la aprobación del programa. Esos entregables siguen en propuesta o desarrollo.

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

Los formularios de Word priorizan la impresión: fondo blanco, encabezados carbón y etiquetas sobre marfil. En presentaciones y piezas digitales se conserva el mismo riel, jerarquía tipográfica, geometría recta y disciplina de acentos; el formato puede adaptarse sin crear otro lenguaje visual.

## Color
Los valores están en [tokens.json](tokens.json). Arena y naranja no se usan para texto pequeño sobre marfil. El naranja nunca representa una etapa. Ningún estado se comunica solo con color.

## Reglas de consistencia
- Un solo acento cromático dominante por pieza; el color de etapa puede actuar como fondo o identificador cuando el contenido lo requiera.
- Los bloques y filetes son rectos; no introducir ornamentos, degradados, sombras decorativas ni formas redondeadas que compitan con el sistema editorial.
- El riel identifica documento, sección o folio; no debe convertirse en una barra gruesa ni desplazar el contenido.
- Barlow Condensed ExtraBold se reserva para titulares y mensajes de alto impacto; Inter sostiene lectura, tablas, etiquetas e interfaces.
- Mantener márgenes amplios, alineación izquierda y jerarquía clara. La composición debe respirar.
- Naranja Mamaya funciona como acento institucional puntual, nunca como color de etapa ni como texto pequeño sobre marfil.
- El color no comunica estados por sí solo: acompañarlo de nombre, icono o texto.

## Formatos
| Pieza | Formato | Generador |
|---|---|---|
| Documento maestro, guías, certificado y sistema de marca | PDF con XeLaTeX | `scripts/pdf.py` |
| Presentación para dirección | PPTX | `scripts/entregables.py` |
| Bitácora | XLSX | `scripts/entregables.py` |
| Fichas que se llenan | DOCX | `scripts/entregables.py` |

## Madurez del arte
Concepto, borrador, en revisión, aprobado y producción. Un borrador no pasa a aprobado por aparecer en un PDF.
