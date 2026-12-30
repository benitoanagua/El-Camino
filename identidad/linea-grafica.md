# El Camino — Línea gráfica documental

**Versión 2.0 · vigente para documentos, presentaciones y piezas institucionales**

## Estado
Esta referencia define el lenguaje editorial de la documentación, presentaciones y piezas institucionales de El Camino. No significa que el logotipo ni la iconografía estén terminados o aprobados.

El sistema documental conserva riel lateral, jerarquía tipográfica, bloques de color y espacio libre. La colección de insignias tiene un lenguaje separado: **Cyberpunk × Anime RPG** de sticker coleccionable. Los dos sistemas conviven y no deben forzarse a una misma estética.

## Dirección
Editorial de alto contraste, inspirada en la estructura de manuales de marca de la industria musical: títulos grandes, bloques de color y mucho espacio libre. Se conservan los colores de El Camino. No se copian logotipos, fotografías, patrones ni tipografías de terceros.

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

Los formularios de Word priorizan la impresión: fondo blanco, encabezados carbón y etiquetas sobre marfil. En presentaciones y piezas digitales se conserva el mismo riel, jerarquía tipográfica, geometría recta y disciplina de acentos.

## Color
Los valores están en [tokens.json](tokens.json). Arena y naranja no se usan para texto pequeño sobre marfil. El naranja nunca representa una etapa. Ningún estado se comunica solo con color.

## Reglas de consistencia
- Un solo acento cromático dominante por pieza documental; el color de etapa puede actuar como fondo o identificador cuando el contenido lo requiera.
- Los bloques y filetes son rectos; no introducir ornamentos, degradados, sombras decorativas ni formas redondeadas que compitan con el sistema editorial.
- El riel identifica documento, sección o folio; no debe convertirse en una barra gruesa ni desplazar el contenido.
- Barlow Condensed ExtraBold se reserva para titulares y mensajes de alto impacto; Inter sostiene lectura, tablas, etiquetas e interfaces.
- Mantener márgenes amplios, alineación izquierda y jerarquía clara. La composición debe respirar.
- Naranja Mamaya funciona como acento institucional puntual, nunca como color de etapa ni como texto pequeño sobre marfil.
- El color no comunica estados por sí solo: acompañarlo de nombre, icono o texto.

## Formatos
| Pieza | Formato | Generador |
|---|---|---|
| Documento maestro, guías, certificado y sistema de marca | PDF con ReportLab | `scripts/pdf.py` |
| Presentación para dirección | PPTX | `scripts/entregables.py` |
| Bitácora | XLSX | `scripts/entregables.py` |
| Fichas que se llenan | DOCX | `scripts/entregables.py` |

Los logotipos y las ilustraciones de marca se entregan exclusivamente en PNG; consultar las guías de identidad e iconografía.

## Madurez del arte
Concepto, borrador, en revisión, aprobado y producción. Un borrador no pasa a aprobado por aparecer en un PDF.