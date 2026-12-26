#!/usr/bin/env python3
"""Genera DOCUMENTO_MAESTRO.md y verifica el repositorio.

Uso: python3 scripts/maestro.py          (genera)
     python3 scripts/maestro.py --check  (falla si está desactualizado o hay enlaces rotos)
"""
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


def main():
    errores = []
    texto = generar()
    if "--check" in sys.argv:
        if not SALIDA.exists() or SALIDA.read_text(encoding="utf-8") != texto:
            errores.append("DOCUMENTO_MAESTRO.md desactualizado: ejecuta python3 scripts/maestro.py")
    else:
        SALIDA.write_text(texto, encoding="utf-8", newline="\n")
    errores += [f"Enlace roto: {e}" for e in enlaces_rotos()]
    print("\n".join(errores) or "Todo en orden.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
