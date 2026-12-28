# Identidad visual

## Estado de definición

La dirección visual seleccionada para el logotipo de El Camino es **Concepto C — Insignia**: un escudo institucional contemporáneo que integra una estrella de orientación, montañas y un camino en espacio negativo.

La familia PNG está incorporada en `identidad/logo/` y agrupada en tres carpetas: `principal/`, `variantes/` y `simbolo/`. Los archivos se han normalizado para eliminar los bordes irregulares de las primeras exportaciones. Son artes de revisión; la aprobación de producción sigue pendiente.

## Formato maestro

El formato de trabajo aprobado para el logotipo es **PNG con transparencia real (canal alfa / RGBA)**.

- No simular transparencia con fondos blancos o cuadriculados.
- Conservar el símbolo independiente para aplicarlo sin el nombre.
- Mantener masas de color sólidas y suficiente separación entre estrella, montañas y camino.
- La variante invertida es blanca pura (`#FFFFFF`) y transparente. No incluye un fondo de color: debe colocarse sobre una superficie oscura.
- La composición monocromática principal usa tinta carbón.
- Para impresión de gran formato se preparará una salida de producción adecuada después de aprobar el arte maestro.

Consulta el [catálogo de logotipo e insignia](logo/README.md) para ver los nombres de archivo y sus usos.

## Dirección de marca

- Personalidad: editorial institucional, sobria y contemporánea.
- Arquitectura: marca propia El Camino respaldada por Mamaya Tech.
- Logotipo original de Mamaya Tech: conservarlo sin modificaciones. La firma tipográfica que aparece en las primeras composiciones es provisional y no reemplaza el original corporativo.
- Símbolo: camino, horizonte y orientación.
- Tipografías del sistema: Barlow Condensed para títulos e identidad; Inter para textos e interfaces.

## Paleta de marca de la insignia

La paleta del logotipo, tomada de la referencia visual seleccionada, es:

| Color | Valor | Uso |
|---|---|---|
| Carbón | #1F2A2D | Contorno y tipografía |
| Teal | #0F766E | Montañas y planos principales |
| Arena | #E9E2D5 | Cielo y camino |
| Naranja | #F5821F | Estrella y acento focal |
| Blanco | #FFFFFF | Elementos de la variante invertida |

Esta paleta de marca es independiente de los colores de las etapas del programa, que se mantienen en [tokens.json](tokens.json). Los valores corporativos de Mamaya Tech deben confirmarse con el original oficial antes de impresión.

## Reglas de uso

- No fusionar ni modificar el logotipo de Mamaya Tech.
- No usar el naranja como color de etapa.
- Mantener contraste y legibilidad en fondos claros y oscuros.
- Usar el símbolo independiente para aplicaciones pequeñas; elegir la versión a color o monocromática según el contraste del fondo.
- Aplicar la variante invertida blanca únicamente sobre fondos oscuros; no añadirle un fondo al archivo.
- No fabricar piezas antes de aprobar sus artes.

## Pendientes del logotipo

1. Validar los lockups y el símbolo en tamaños grandes y pequeños.
2. Completar pruebas de tamaño mínimo, contraste y reproducción.
3. Sustituir la firma tipográfica provisional por el recurso original de Mamaya Tech en las composiciones corporativas que lo requieran.
4. Preparar archivos de producción y probarlos con imprenta.
5. Documentar área de seguridad, tamaño mínimo y fondos permitidos.

## Flujo de trabajo

Los cambios de identidad visual se desarrollarán directamente en la rama `main`. No crear una rama de identidad separada para esta etapa.

## Iconografía

Consulta el [sistema iconográfico](iconografia.md) y el [registro de arte pendiente](iconos/pendientes.md). Las especificaciones conceptuales se conservan; las ilustraciones anteriores se retiraron y deberán rehacerse en PNG dentro de la dirección aprobada.

## Archivos

- [Catálogo de logotipo e insignia](logo/README.md).
- [Registro de arte pendiente](iconos/pendientes.md).
- Fuentes Barlow Condensed e Inter en `fuentes/`, con sus licencias OFL.
