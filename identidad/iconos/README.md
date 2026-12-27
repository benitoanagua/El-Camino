# Sistema vectorial — primera versión de trabajo

**Estado:** propuesta visual inicial para revisión. No se considera arte aprobado para fabricación.

## Identidad principal
- `logo/el-camino-horizontal-color.svg`
- `logo/el-camino-horizontal-monocromo.svg`
- `logo/el-camino-simbolo-color.svg`
- `logo/el-camino-simbolo-monocromo.svg`

El símbolo integra tres ideas: arco de acompañamiento, camino ascendente y horizonte. El logotipo usa Barlow Condensed como fuente declarada en el SVG; antes de producción debe convertirse a contornos con la versión oficial de la fuente para evitar sustituciones.

## Iconos
Hay una versión a color y otra monocromática de cada pieza en `color/` y `monocromo/`. El contenedor identifica la familia: arco para etapas, círculo para Aprendiz, escudo para Guardián y hexágono para equipo.

| Código | Pieza | Metáfora |
|---|---|---|
| ICO-01 | Caminante | iniciado |
| ICO-02 | Brújula | aprendiz |
| ICO-03 | Fortaleza | guardian |
| ICO-04 | Antorcha | maestro |
| ICO-05 | Lectura | aprendiz |
| ICO-06 | Memoria | aprendiz |
| ICO-07 | Huella Clara | aprendiz |
| ICO-08 | Doble Check | aprendiz |
| ICO-09 | Pido Refuerzos | aprendiz |
| ICO-10 | Foco | aprendiz |
| ICO-11 | Detective de Raíz | guardian |
| ICO-12 | Puente | guardian |
| ICO-13 | Nunca Más | guardian |
| ICO-14 | Legado | guardian |
| ICO-15 | Misión Conjunta | equipo |
| ICO-16 | Señal de Gratitud | equipo |

## Construcción
- SVG 128 × 128, fondo transparente.
- Rellenos planos y trazos de grosor coherente.
- Sin filtros, máscaras, degradados ni imágenes rasterizadas.
- Naranja reservado a un detalle focal.
- La versión monocromática usa una sola tinta negra.
- Los diseños son primeros vectores conceptuales; requieren prueba óptica a 24 px, 2,5 cm y aplicaciones físicas antes de considerarse finales.

## Nota técnica
Los SVG se mantienen como paths, círculos y formas nativas editables. El wordmark conserva texto para facilitar edición; convertir el texto a curvas en el archivo de producción.
