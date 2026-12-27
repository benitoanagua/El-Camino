#!/usr/bin/env python3
"""Genera DOCUMENTO_MAESTRO.md y verifica el repositorio.

Uso: python3 scripts/maestro.py          (genera)
     python3 scripts/maestro.py --check  (falla si está desactualizado o hay enlaces rotos)
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "DOCUMENTO_MAESTRO.md"
FUENTES = sorted((RAIZ / "programa").glob("*.md")) + [RAIZ / "implementacion" / "plan.md"]

VERSION = (RAIZ / "VERSION").read_text(encoding="utf-8").strip()

PORTADA = f"""<!-- Archivo generado por scripts/maestro.py. No editar a mano. -->
# EL CAMINO
## Programa de desarrollo, reconocimiento y transferencia de conocimiento

**Una iniciativa de Mamaya Tech**
**Documento maestro — Versión {VERSION} (propuesta para aprobación)**

> Este es el camino.
"""

CIERRE = """**Un buen analista resuelve problemas. Un Maestro desarrolla personas capaces de resolverlos.**

# ESTE ES EL CAMINO.
"""


def generar():
    numero = 0
    partes = [PORTADA]
    for fuente in FUENTES:
        lineas = []
        for linea in fuente.read_text(encoding="utf-8").strip().split("\n"):
            linea = linea.replace("](../", "](")  # el maestro está en la raíz
            if linea.startswith("## "):
                numero += 1
                linea = f"## {numero}. {linea[3:]}"
            lineas.append(linea)
        partes.append("\n".join(lineas) + "\n")
    partes.append(CIERRE)
    return "\n".join(partes)


def enlaces_rotos():
    for md in RAIZ.rglob("*.md"):
        for destino in re.findall(r"\]\(([^)#]+)", md.read_text(encoding="utf-8")):
            if not destino.startswith(("http:", "https:", "mailto:")) and not (md.parent / destino).exists():
                yield f"{md.relative_to(RAIZ)} -> {destino}"


def colores():
    """Colores por nombre, con identidad/tokens.json como única fuente."""
    c = json.loads((RAIZ / "identidad" / "tokens.json").read_text(encoding="utf-8"))["color"]
    return {
        "Arena": c["stage"]["iniciado"], "Azul": c["stage"]["aprendiz"],
        "Verde": c["stage"]["guardian"], "Carbón": c["stage"]["maestro"],
        "Marfil": c["surface"]["canvas"], "Naranja Mamaya": c["brand"]["accent"],
        "Gris Mamaya": c["brand"]["signature"],
    }


def colores_distintos():
    paleta = colores()
    for ruta in ("identidad/README.md", "marca/03-visual.md"):
        texto = (RAIZ / ruta).read_text(encoding="utf-8")
        for nombre, valor in paleta.items():
            if not re.search(rf"\|\s*{nombre}\s*\|\s*{valor}\s*\|", texto):
                yield f"{ruta}: {nombre} debe ser {valor}"


    texto = (RAIZ / "marca" / "06-sistema-digital.md").read_text(encoding="utf-8")
    for token, nombre in (
        ("fondo", "Marfil"), ("texto", "Carbón"), ("etapa.iniciado", "Arena"), ("etapa.aprendiz", "Azul"),
        ("etapa.guardian", "Verde"), ("etapa.maestro", "Carbón"), ("acento", "Naranja Mamaya"),
    ):
        if f"| color.{token} | {paleta[nombre]} |" not in texto:
            yield f"marca/06-sistema-digital.md: color.{token} debe ser {paleta[nombre]}"


def bitacora_distinta():
    columnas = (RAIZ / "plantillas" / "bitacora.csv").read_text(encoding="utf-8").strip().split(",")
    if len(columnas) != len(set(columnas)) or "estado" not in columnas:
        yield "plantillas/bitacora.csv: columnas repetidas o falta 'estado'"


def main():
    errores = []
    texto = generar()
    if "--check" in sys.argv:
        if not SALIDA.exists() or SALIDA.read_text(encoding="utf-8") != texto:
            errores.append("DOCUMENTO_MAESTRO.md desactualizado: ejecuta python3 scripts/maestro.py")
    else:
        SALIDA.write_text(texto, encoding="utf-8", newline="\n")
    errores += [f"Enlace roto: {e}" for e in enlaces_rotos()]
    errores += [*colores_distintos(), *bitacora_distinta()]
    print("\n".join(errores) or "Todo en orden.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
