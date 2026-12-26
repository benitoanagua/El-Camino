#!/usr/bin/env python3
"""Genera los PDF: documento maestro y sistema de marca (ver marca.py).

Uso: pip install -r requirements.txt && python3 scripts/pdf.py"""
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from maestro import RAIZ, VERSION, generar

SALIDA = RAIZ / "salida"
ID = RAIZ / "identidad"
LOGO = ID / "logo" / "mamaya-tech.png"
for nombre in ("Manrope-Bold", "Inter-Regular", "Inter-Bold"):
    pdfmetrics.registerFont(TTFont(nombre, str(ID / "fuentes" / f"{nombre}.ttf")))
pdfmetrics.registerFontFamily("Inter-Regular", normal="Inter-Regular", bold="Inter-Bold",
                              italic="Inter-Regular", boldItalic="Inter-Bold")


def leer(ruta):
    return (RAIZ / ruta).read_text(encoding="utf-8")


def tablas(texto):
    """Devuelve cada tabla Markdown como lista de filas."""
    grupos, actual = [], []
    for linea in texto.split("\n") + [""]:
        if linea.startswith("|"):
            celdas = [c.strip() for c in linea.strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in celdas):
                actual.append(celdas)
        elif actual:
            grupos.append(actual)
            actual = []
    return grupos


def seccion(texto, titulo):
    hallado = re.search(rf"(?ms)^## {re.escape(titulo)}\n(.*?)(?=^#{{1,2}} |\Z)", texto)
    if not hallado:
        raise SystemExit(f"Falta la sección '{titulo}'")
    return hallado[1]


PALETA = {f[0]: f[1] for f in tablas(seccion(leer("identidad/README.md"), "Paleta de referencia"))[0][1:]}
NARANJA, CARBON, MARFIL = (colors.HexColor(PALETA[k]) for k in ("Naranja Mamaya", "Carbón", "Marfil"))


def estilo(nombre, **kw):
    base = dict(fontName="Inter-Regular", fontSize=9.5, leading=13.5, textColor=CARBON, spaceAfter=4)
    return ParagraphStyle(nombre, **{**base, **kw})


E = {
    "h1": estilo("h1", fontName="Manrope-Bold", fontSize=20, leading=25, spaceBefore=6, spaceAfter=10),
    "h2": estilo("h2", fontName="Manrope-Bold", fontSize=13.5, leading=18, spaceBefore=10, spaceAfter=6),
    "h3": estilo("h3", fontName="Manrope-Bold", fontSize=11, leading=15, spaceBefore=6),
    "p": estilo("p"),
    "li": estilo("li", leftIndent=12, bulletIndent=2, spaceAfter=2),
    "celda": estilo("celda", fontSize=8, leading=10.5, spaceAfter=0),
    "pie": estilo("pie", fontSize=7.5, leading=10, alignment=1),
}


def linea(t):
    t = escape(t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)


def tabla(filas):
    n = len(filas[0])
    ancho = 174 * mm
    largos = [max(8, min(45, max(len(f[i]) for f in filas))) for i in range(n)]
    t = Table([[Paragraph(linea(c), E["celda"]) for c in f] for f in filas],
              colWidths=[ancho * l / sum(largos) for l in largos], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), MARFIL),
                           ("LINEBELOW", (0, 0), (-1, 0), 1.2, NARANJA),
                           ("LINEBELOW", (0, 1), (-1, -1), 0.3, colors.lightgrey),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return [t, Spacer(1, 6)]


def markdown(texto):
    flujo, filas = [], []
    for l in re.sub(r"<!--.*?-->", "", texto, flags=re.S).split("\n") + [""]:
        if l.startswith("|"):
            filas.append(l)
            continue
        if filas:
            flujo += tabla(tablas("\n".join(filas))[0])
            filas = []
        l = l.strip()
        if not l or l == "---":
            continue
        if m := re.match(r"(#{1,3}) (.+)", l):
            flujo.append(Paragraph(linea(m[2]), E[f"h{len(m[1])}"]))
        elif m := re.match(r"(?:-|(\d+\.)) (.+)", l):
            flujo.append(Paragraph(linea(m[2]), E["li"], bulletText=m[1] or "•"))
        else:
            flujo.append(Paragraph(linea(l.removeprefix("> ")), E["p"]))
    return flujo


def pagina(lienzo, doc):
    lienzo.saveState()
    lienzo.setFillColor(NARANJA)
    lienzo.rect(0, A4[1] - 3 * mm, A4[0], 3 * mm, stroke=0, fill=1)
    lienzo.setFillColor(CARBON)
    lienzo.setFont("Inter-Regular", 7.5)
    lienzo.drawString(18 * mm, 10 * mm, f"El Camino · versión {VERSION} · propuesta para aprobación")
    lienzo.drawRightString(A4[0] - 18 * mm, 10 * mm, str(doc.page))
    lienzo.restoreState()


def guardar(nombre, flujo, titulo):
    doc = SimpleDocTemplate(str(SALIDA / nombre), pagesize=A4, title=titulo, author="Mamaya Tech",
                            leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm, bottomMargin=18 * mm)
    doc.build(flujo, onFirstPage=pagina, onLaterPages=pagina)


def iconos():
    piezas = []
    for t in tablas(leer("identidad/iconografia.md")):
        for f in t[1:]:
            if f[0].startswith("ICO-"):
                # Las etapas traen "Concepto: detalle" en la tercera columna.
                piezas.append(f[:3])
    if len(piezas) != 16:
        raise SystemExit(f"Se esperaban 16 piezas en iconografia.md y hay {len(piezas)}")
    return piezas


def main():
    SALIDA.mkdir(exist_ok=True)
    from marca import generar_marca

    generar_marca()
    guardar("documento-maestro.pdf", markdown(generar()), "El Camino: Documento maestro")
    print("Generado salida/documento-maestro.pdf")


if __name__ == "__main__":
    main()
