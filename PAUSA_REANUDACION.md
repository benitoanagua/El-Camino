# El Camino — Pausa y reanudación

**Estado:** PAUSADO por decisión del usuario  
**Fecha de corte:** 30 de diciembre de 2026  
**Rama de trabajo:** `main`  
**Referencia de estado previa a esta consolidación:** `86e0a28`

Este archivo conserva las decisiones acordadas para poder retomar el proyecto sin volver a explorar ni contradecirlas. La pausa no significa cancelación.

## 1. Decisiones congeladas

### Formatos
- Los activos visuales de El Camino se trabajan y entregan exclusivamente en **PNG**.
- No crear, solicitar, mantener ni entregar SVG.
- PNG con transparencia real cuando corresponda.
- Para la iconografía se produce una sola versión principal a color por pieza.
- No preparar variantes monocromáticas, invertidas ni simplificadas en esta etapa. El usuario las derivará manualmente si las necesita.

### Dirección de iconografía
- **Cyberpunk × Anime RPG**, con tono juvenil, épico, tecnológico y coleccionable.
- Inspiración de insignias de videojuego RPG, anime original y stickers de laptop.
- Siluetas claras, contornos definidos, borde blanco/marfil tipo troquel, sombreado tipo cel, efectos energéticos y detalles holográficos/circuitales usados con moderación.
- Mantener la paleta oficial de `identidad/tokens.json`; el cian neón es un acento secundario y no sustituye los colores de etapa.
- Fondo transparente en el archivo final; los fondos oscuros o escenarios urbanos solo pueden aparecer en láminas de presentación.
- No usar personajes, logotipos ni símbolos reconocibles de franquicias existentes.

### Rotulación
Cada una de las 16 insignias lleva una sola palabra en español, integrada en una placa o banda legible. Las palabras de la tabla son rótulos gráficos propuestos; no cambian el nombre oficial ni los criterios del programa.

| Código | Nombre oficial / concepto | Palabra visible |
|---|---|---|
| ICO-01 | Iniciado — Caminante | INICIADO |
| ICO-02 | Aprendiz — Brújula | APRENDIZ |
| ICO-03 | Guardián — Fortaleza | GUARDIÁN |
| ICO-04 | Maestro — Antorcha | MAESTRO |
| ICO-05 | Lectura | LECTURA |
| ICO-06 | Memoria | MEMORIA |
| ICO-07 | Huella Clara | HUELLA |
| ICO-08 | Doble Check | VALIDADO |
| ICO-09 | Pido Refuerzos | APOYO |
| ICO-10 | Foco | FOCO |
| ICO-11 | Detective de Raíz | RAÍCES |
| ICO-12 | Puente | PUENTE |
| ICO-13 | Nunca Más | PREVENCIÓN |
| ICO-14 | Legado | LEGADO |
| ICO-15 | Misión Conjunta | EQUIPO |
| ICO-16 | Señal de Gratitud | GRATITUD |

La palabra de marca del logotipo principal sigue siendo **EL CAMINO**; la regla de una palabra aplica a cada insignia de la colección.

## 2. Estado real al pausar

- La documentación del programa y de gobierno sigue siendo propuesta pendiente de aprobación de Dirección.
- Los PNG actuales del logotipo existen en el repositorio, pero el usuario no aprobó su calidad visual. Se conservan solo como referencia/revisión; no usarlos para producción.
- `mamaya-tech.png` es el recurso corporativo original y debe permanecer intacto.
- No hay 16 archivos PNG individuales finales de iconografía incorporados al repositorio.
- Las láminas generales generadas durante la exploración son referencias de dirección, no artes maestras ni archivos individuales de producción.
- No se ha aprobado ningún adhesivo, pin, portacredencial, llavero, anillo, troquel, material ni proveedor.

## 3. Trabajo pendiente al reanudar

1. Revisar la referencia visual de dirección y preparar una primera insignia individual representativa, con su palabra.
2. Comprobar que el acabado anime/cyberpunk, la energía visual y la lectura del rótulo funcionan como sticker real.
3. Ajustar esa primera pieza antes de producir la serie.
4. Crear las 16 ilustraciones individuales, cada una como PNG principal a color con transparencia.
5. Revisar texto, contornos, artefactos, transparencia y legibilidad en tamaño real.
6. Incorporar los PNG maestros al directorio `identidad/iconos/` y actualizar el catálogo.
7. Solo después de aprobar las artes, definir medidas, troqueles, materiales, pruebas y cotizaciones.

## 4. Fuera del alcance de la siguiente etapa

- Variantes monocromáticas, invertidas o simplificadas de iconografía.
- SVG u otros formatos vectoriales de entrega.
- Fabricación o compra de reconocimientos físicos.
- Cambios a los nombres oficiales de las etapas, los logros o sus reglas.
- Cambios al logotipo de Mamaya Tech.

## 5. Archivos de referencia

- [Sistema iconográfico](identidad/iconografia.md)
- [Catálogo y palabras de las 16 piezas](identidad/iconos/README.md)
- [Pendientes de iconografía](identidad/iconos/pendientes.md)
- [Identidad visual](identidad/README.md)
- [Catálogo de logotipo](identidad/logo/README.md)
- [Catálogo maestro de entregables](entregables.md)
- [Registro de aprobaciones](implementacion/aprobaciones.md)

## 6. Regla de continuidad

Al reanudar, partir de este punto de control y trabajar en la rama `main`. No volver a generar variantes ni a cambiar la dirección artística sin una nueva decisión expresa del usuario.