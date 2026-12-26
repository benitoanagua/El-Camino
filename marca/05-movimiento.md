# Guía de movimiento
El movimiento expresa avance: entra desde abajo o desde la izquierda y se asienta sin rebotes.

## Duraciones y comportamiento
| Acción | Duración | Comportamiento |
|---|---|---|
| Pulsar o resaltar | 120 ms | Cambio de color |
| Aparecer una tarjeta | 240 ms | Sube 8 px y se funde |
| Avanzar el progreso | 600 ms | El camino se dibuja |
| Ganar una insignia | 900 ms | Se traza el contorno y luego se llena |
| Cambiar de etapa | 1600 ms | El horizonte cambia al color nuevo |

Curva de entrada: cubic-bezier(0.2, 0, 0, 1). Si la persona prefiere menos movimiento, se reemplaza por un fundido corto. Sin destellos, y el sonido es opcional.

<!-- pagina: tiempos -->
