# Cambios
## 3.1 (propuesta)
- Documento maestro corregido y movido a la raíz.
- Matrices, evaluación, reglamento, mentoría, fichas y plantilla de Bitácora.
- Iconografía ajustada; 16 piezas con Misión Conjunta y Señal de Gratitud.
- Frases de cultura popular.
- Fuentes únicas, README con contenido propio y corrección de rutas.

## Reestructuración (sobre 3.1)
- `programa/` es la única fuente; el documento maestro se genera.
- Carpetas simplificadas y sin archivos de relleno.
- Verificación automática, `.gitattributes` y `.gitignore`.

## Brandbook y PDF
- `scripts/pdf.py` genera brandbook y documento maestro.
- Logotipo, fuentes, recortes provisionales y lista de arte pendiente.
- Validación de Aprendiz corregida y suplencia inicial.
- `verificar.py` pasa a `maestro.py`; versión en `VERSION`.

## Sistema de marca
- `marca/` con las siete partes y `scripts/marca.py`, que genera el PDF 16:9.
- Reemplaza al brandbook anterior.
