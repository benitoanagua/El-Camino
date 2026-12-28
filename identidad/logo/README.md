# Logotipo e insignia — Concepto C

Familia de activos PNG del sistema de identidad, organizada por función.

## Carpetas

### `principal/`
- `el-camino-principal-color.png`: composición principal a color.

### `variantes/`
- `el-camino-principal-monocromo.png`: composición completa a una tinta carbón.
- `el-camino-invertido.png`: composición completa en blanco puro para fondos oscuros.

### `simbolo/`
- `el-camino-simbolo-color.png`: insignia independiente a color.
- `el-camino-simbolo-monocromo.png`: insignia independiente a una tinta.
- `el-camino-simbolo-lineal.png`: contorno independiente para usos secundarios; comprobar legibilidad en el tamaño final.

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

- Todos los archivos son PNG con canal alfa real; los fondos transparentes no se imprimen.
- La variante invertida contiene únicamente elementos blancos visibles (`#FFFFFF`); no incorpora un fondo carbón. Debe colocarse sobre una superficie oscura, que la aplicación proporciona.
- La versión monocromática principal utiliza una sola tinta carbón.
- No deformar, recolorear ni reconstruir el escudo.
- La firma «MAMAYA TECH» de estas composiciones es tipográfica y provisional. No es el logotipo corporativo oficial. El PNG original se conserva intacto en `mamaya-tech.png` y deberá usarse en composiciones corporativas finales cuando corresponda.
- Estos archivos son artes de revisión, no autorización de fabricación. Validar tamaños, contraste y reproducción antes de aprobarlos.
- La versión lineal requiere una prueba de escala antes de asignarle usos de tamaño mínimo.

