#!/usr/bin/env python3
"""Genera DOCUMENTO_MAESTRO.md y verifica el repositorio.

Uso: python3 scripts/maestro.py          (genera)
     python3 scripts/maestro.py --check  (sincroniza el documento y valida enlaces)
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit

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


def normalizar_enlaces(linea, fuente):
    """Convierte los enlaces relativos de cada fuente a rutas relativas a la raíz."""
    patron = re.compile(r"(!?\[[^\]]*\]\()([^\s)]+)(\))")

    def reemplazar(match):
        destino = match.group(2)
        partes = urlsplit(destino)
        if partes.scheme or partes.netloc or not partes.path:
            return match.group(0)
        ruta = (fuente.parent / unquote(partes.path)).resolve()
        try:
            relativa = ruta.relative_to(RAIZ.resolve()).as_posix()
        except ValueError:
            return match.group(0)
        nuevo = urlunsplit(("", "", relativa, partes.query, partes.fragment))
        return f"{match.group(1)}{nuevo}{match.group(3)}"

    return patron.sub(reemplazar, linea)


def generar():
    numero = 0
    partes = [PORTADA]
    for fuente in FUENTES:
        lineas = []
        for linea in fuente.read_text(encoding="utf-8").strip().split("\n"):
            linea = normalizar_enlaces(linea, fuente)
            if linea.startswith("## "):
                numero += 1
                linea = f"## {numero}. {linea[3:]}"
            lineas.append(linea)
        partes.append("\n".join(lineas) + "\n")
    partes.append(CIERRE)
    return "\n".join(partes)


def enlaces_rotos():
    patron = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
    for md in RAIZ.rglob("*.md"):
        if any(parte in {".git", ".venv", "__pycache__"} for parte in md.parts):
            continue
        texto = md.read_text(encoding="utf-8")
        for destino in patron.findall(texto):
            partes = urlsplit(destino.strip().split()[0].strip("<>"))
            if partes.scheme or partes.netloc or not partes.path:
                continue
            ruta = md.parent / unquote(partes.path)
            if not ruta.exists():
                yield f"{md.relative_to(RAIZ)} -> {partes.path}"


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
            SALIDA.write_text(texto, encoding="utf-8", newline="\\n")
            print("DOCUMENTO_MAESTRO.md regenerado desde sus fuentes.")
    else:
        SALIDA.write_text(texto, encoding="utf-8", newline="\\n")
    errores += [f"Enlace roto: {e}" for e in enlaces_rotos()]
    errores += [*colores_distintos(), *bitacora_distinta()]
    print("\n".join(errores) or "Todo en orden.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
