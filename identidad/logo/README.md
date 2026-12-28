# Logotipo e insignia — Concepto C

Familia de activos del sistema de identidad, organizada por función. Los archivos son artes de revisión; la aprobación de producción sigue pendiente.

## Composición principal

- `principal/el-camino-principal-color.png`: composición principal a color.
- `principal/el-camino-principal-color.svg`: contenedor SVG con el PNG original incrustado.
- `variantes/el-camino-principal-monocromo.png`: composición completa a una tinta carbón.
- `variantes/el-camino-principal-monocromo.svg`: contenedor SVG con el PNG monocromático incrustado.
- `variantes/el-camino-invertido.png`: composición completa en blanco puro para fondos oscuros, con transparencia real.
- `variantes/el-camino-invertido.svg`: contenedor SVG con el PNG invertido incrustado.

## Símbolo independiente

- `simbolo/el-camino-simbolo-color.png`: insignia independiente a color.
- `simbolo/el-camino-simbolo-monocromo.png`: insignia independiente a una tinta carbón.

## Paleta de la insignia

| Color | HEX |
|---|---|
| Carbón | `#1F2A2D` |
| Teal | `#0F766E` |
| Arena | `#E9E2D5` |
| Acento | `#F5821F` |
| Blanco invertido | `#FFFFFF` |

Esta paleta corresponde al logotipo. Los colores de las cuatro etapas del programa permanecen definidos por separado en `identidad/tokens.json`.

## Reglas y estado

- Los PNG de la composición principal comparten dimensiones, proporciones y transparencia.
- La variante monocromática conserva la arena como espacio negativo y utiliza carbón para las áreas de marca.
- La variante invertida utiliza blanco puro para todos los elementos visibles y conserva el canal de transparencia; no contiene fondo oscuro.
- Los archivos SVG de la composición principal incluyen el PNG correspondiente como imagen incrustada. Son compatibles con flujos que requieren contenedores SVG, pero **no son trazados vectoriales editables**.
- No deformar, recolorear ni reconstruir el escudo.
- La firma «MAMAYA TECH» de estas composiciones es tipográfica y provisional. No es el logotipo corporativo oficial. El PNG original se conserva intacto en `mamaya-tech.png` y deberá usarse en composiciones corporativas finales cuando corresponda.
- No fabricar piezas antes de aprobar los artes y validar reproducción, contraste y uso de la firma corporativa.
