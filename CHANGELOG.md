# Cambios

## Pausa y consolidación de identidad visual — 2026-12-30
- Registrado el estado de pausa y el punto de reanudación del proyecto.
- Consolidada la dirección de iconografía Cyberpunk × Anime RPG, con enfoque de sticker coleccionable, juvenil, épico y tecnológico.
- Definida una palabra visual única por cada una de las 16 insignias, sin modificar los nombres oficiales de los logros del programa.
- Fijada la entrega de iconografía en una sola versión principal a color por pieza, en PNG con transparencia real. Las variantes se dejan para manipulación manual posterior.
- Eliminadas contradicciones documentales que ofrecían SVG o pedían variantes monocromáticas/invertidas de las nuevas insignias.
- Aclarado que los tableros de referencia generados son exploraciones de estilo, no las 16 artes maestras finales.
- No se modificaron imágenes ni activos binarios en esta consolidación.

## Gobernanza y puesta en marcha
- Documentadas las responsabilidades y límites de Dirección, líder, Consejo, maestros e integrantes.
- Formalizadas como propuestas pendientes de aprobación la composición y mecánica del Consejo, con reglas de conflicto de interés, recusación y suplencia.
- Añadido registro de decisiones pendientes para instalación, mandato del Consejo, presupuesto, Bitácora y autorización del piloto.
- Aclarado el uso provisional y controlado de la Bitácora hasta que Dirección seleccione la herramienta oficial.
- Reforzados en el Manual del Maestro los límites de validación, autoridad y confidencialidad.

## Segunda pasada de saneamiento
- Aclarado el avance a Guardián y Maestro: los logros se validan según el procedimiento ordinario; el Consejo aprueba el paso a Maestro.
- Ajustada la ficha de evaluación para aplicar el periodo de evidencia específico de cada logro y no imponer una regla temporal universal.
- Alineados la presentación y el informe del piloto con los cuatro criterios de aprobación; documentado cómo calcular los indicadores.
- Unificado el concepto de ICO-13 (Nunca Más) con el registro vigente: escudo que corta o interrumpe un ciclo.
- Alineadas las rutas del kit de activos con la estructura real de `identidad/`; aclarado el uso provisional de artes y sus ubicaciones previstas.
- Documentado el uso de Arial Narrow y Arial como sustitutos compatibles en Office, sin cambiar las fuentes maestras Barlow Condensed e Inter.
- Añadida la generación DOCX del certificado para acompañar la salida PDF.

## Limpieza de repositorio
- Retirados los recortes PNG de iconografía derivados de la lámina 3.0 y la lámina obsoleta; no eran artes maestras ni material de producción.
- Actualizados los documentos de identidad y entregables para reflejar que las 16 artes siguen pendientes de creación/aprobación.

## 3.3 (propuesta)
- Nueva línea gráfica: riel lateral, títulos condensados y bloques de color, con los mismos colores.
- Fichas en Word; presentación y Bitácora con el mismo estilo.
- Barlow Condensed reemplaza a Manrope.

## 3.2 (propuesta)
- Maestro con título permanente; Memoria, Legado, requisito de Iniciado y Consejo fundador aclarados.
- Piloto de 4 meses, línea base e indicadores definidos.
- Bitácora con estados; ficha de evaluación, certificado, guía de uso y manual del Maestro.
- Presupuesto estructurado y estado de entregables.
- Contraste y portada del sistema de marca; colores desde `identidad/tokens.json`, verificados en CI.
- Bitácora en Excel y presentación para dirección generadas por script.
- Plantilla de Biblioteca; informe del piloto, sostenibilidad y revisión anual.
- CI con Python fijo, sin ejecuciones duplicadas.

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
