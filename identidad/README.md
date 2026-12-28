# Identidad visual

## Estado de definición

La dirección visual seleccionada para el logotipo de El Camino es **Concepto C — Insignia**. La exploración elegida combina un escudo contemporáneo, una estrella de orientación, montañas y un camino en espacio negativo.

La selección define la dirección creativa, pero no significa que el arte final esté aprobado para producción. El escudo todavía debe revisarse en tamaños reducidos, fondos claros y oscuros, y reproducción monocromática.

## Formato maestro del logotipo

El formato de trabajo aprobado para el arte principal es **PNG con transparencia real (canal alfa / RGBA)**.

- El PNG transparente será el recurso maestro de uso inmediato.
- No se continuará desarrollando el logotipo mediante SVG dibujado manualmente. Las versiones SVG generadas en la exploración anterior no representan el diseño aprobado y no deben utilizarse como arte final.
- No incrustar el nombre «EL CAMINO» ni la firma «MAMAYA TECH» dentro del símbolo maestro. El escudo debe poder utilizarse solo; los logotipos compuestos se prepararán como composiciones independientes.
- Mantener bordes limpios, masas de color sólidas y suficiente separación entre estrella, montañas y camino.
- No simular transparencia con un fondo cuadriculado. El archivo debe tener canal alfa real.
- Para impresión de gran formato o producción que requiera escalado ilimitado, se evaluará una fuente vectorial profesional después de aprobar el PNG maestro. No se improvisará un SVG manual.

El recurso PNG generado durante la exploración está pendiente de incorporarse al repositorio en `identidad/logo/`. Hasta que se publique y revise ese archivo, el arte se considera **propuesta de trabajo**, no activo definitivo.

## Dirección de marca

- Personalidad: editorial institucional de alto contraste.
- Arquitectura: marca propia El Camino respaldada por Mamaya Tech.
- Logotipo Mamaya Tech: conservar el original sin modificaciones; la firma institucional debe ser secundaria y utilizar el recurso corporativo original cuando corresponda.
- Símbolo del programa: camino, horizonte y orientación. La estrella funciona como referencia de propósito y dirección.
- Tipografías del sistema: Barlow Condensed para títulos e identidad; Inter para textos e interfaces.

## Paleta de referencia

La fuente de los valores es [tokens.json](tokens.json); la verificación automática comprueba su consistencia.

| Token | Valor de referencia | Uso |
|---|---|---|
| Arena | #C8A477 | Iniciado |
| Azul | #176477 | Aprendiz |
| Verde | #287653 | Guardián |
| Carbón | #292C2D | Maestro |
| Marfil | #F5F1E8 | Fondos |
| Naranja Mamaya | #F5821F | Acento institucional, nunca una etapa |
| Gris Mamaya | #334646 | Firma corporativa |

La paleta queda fijada como referencia de diseño para esta línea gráfica. Los códigos corporativos de Mamaya Tech se midieron sobre el PNG disponible y deben confirmarse con el vector oficial antes de producción impresa; los valores digitales no sustituyen una conversión CMYK/Pantone validada por imprenta.

## Reglas de uso

- No fusionar los logotipos de El Camino y Mamaya Tech.
- No recolorear, deformar ni aplicar efectos al logotipo original de Mamaya Tech.
- El naranja Mamaya no es color de etapa.
- Mantener contraste y legibilidad en fondos claros y oscuros.
- La transparencia del PNG debe ser real; no añadir fondos blancos o cuadriculados al archivo maestro.
- No utilizar las antiguas propuestas SVG como logotipo aprobado.
- No fabricar piezas antes de aprobar sus artes.

## Pendientes del logotipo

1. Incorporar el PNG maestro con transparencia real en `identidad/logo/`.
2. Revisar su legibilidad en tamaños grandes y pequeños.
3. Preparar variantes de color, monocromática e invertida a partir del mismo arte aprobado.
4. Definir las composiciones con el nombre «EL CAMINO» y la firma corporativa secundaria.
5. Documentar área de seguridad, tamaño mínimo y fondos permitidos después de las pruebas.

## Flujo de trabajo del repositorio

Los cambios de identidad visual se desarrollarán directamente en la rama `main`, según la instrucción de trabajo vigente. No crear una rama de identidad separada para esta etapa.

## Iconografía

Consulta el [sistema iconográfico](iconografia.md) y el [registro de arte pendiente](iconos/pendientes.md). Hay una primera familia SVG conceptual en `iconos/`, todavía pendiente de revisión y aprobación como arte maestro o de producción.

## Archivos

- [Registro de arte pendiente](iconos/pendientes.md).
- Fuentes Barlow Condensed e Inter en `fuentes/`, con sus licencias OFL.
