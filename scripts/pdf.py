#!/usr/bin/env python3
"""Genera salida/brandbook.pdf y salida/documento-maestro.pdf desde el contenido del repo.

Uso: pip install -r requirements.txt && python3 scripts/pdf.py
Arte final: identidad/iconos/final/ICO-xx.png reemplaza al borrador del mismo código.
"""
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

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


def imagen(ruta, ancho, alto):
    img = Image(str(ruta))
    img._restrictSize(ancho, alto)
    return img


def rejilla(piezas, columnas, alto):
    """piezas: filas [código, nombre, concepto] de identidad/iconografia.md."""
    celdas = []
    for codigo, nombre, concepto in piezas:
        final = ID / "iconos" / "final" / f"{codigo}.png"
        borrador = ID / "iconos" / "borrador" / f"{codigo}.png"
        arte = final if final.exists() else borrador if borrador.exists() else None
        estado = "Final" if arte == final else "Borrador" if arte else "Pendiente"
        if estado == "Borrador" and codigo in ("ICO-06", "ICO-10", "ICO-13"):
            estado = "Borrador con el concepto anterior"
        nombre = nombre.split(":")[0]
        vista = imagen(arte, 174 * mm / columnas - 8 * mm, alto) if arte else Paragraph("Sin arte todavía", E["pie"])
        celdas.append([vista, Paragraph(f"<b>{codigo} · {linea(nombre)}</b><br/>{linea(concepto)}<br/><i>{estado}</i>", E["pie"])])
    celdas += [[""]] * (-len(celdas) % columnas)
    t = Table([celdas[i:i + columnas] for i in range(0, len(celdas), columnas)],
              colWidths=[174 * mm / columnas] * columnas)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    return t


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


def brandbook():
    fundamentos = leer("programa/01-fundamentos.md")
    identidad = leer("identidad/README.md")
    piezas = iconos()
    h = lambda t: Paragraph(t, E["h1"])
    f = [Spacer(1, 55 * mm), imagen(LOGO, 70 * mm, 20 * mm), Spacer(1, 18 * mm),
         Paragraph("EL CAMINO", estilo("t", fontName="Manrope-Bold", fontSize=42, leading=48, alignment=1)),
         Paragraph("Brandbook", estilo("s", fontSize=16, leading=22, alignment=1, textColor=NARANJA)),
         Paragraph("Programa de desarrollo, reconocimiento y transferencia de conocimiento", E["pie"]),
         PageBreak(), h("Esencia")]
    for titulo in ("Visión", "Credo", "Valores"):
        f += [Paragraph(titulo, E["h2"])] + markdown(seccion(fundamentos, titulo))
    f += [PageBreak(), h("Marca")] + markdown("## Dirección\n" + seccion(identidad, "Dirección aprobada"))
    f += [Spacer(1, 8), imagen(LOGO, 90 * mm, 25 * mm), Spacer(1, 8)]
    f += markdown("## Reglas\n" + seccion(identidad, "Reglas"))
    f += markdown("## Símbolo del programa\n" + seccion(identidad, "Símbolo del programa") + "\n*Vector pendiente.*")
    f += [PageBreak(), h("Color")]
    muestras = [["", Paragraph(f"<b>{n}</b><br/>{c}", E["p"])] for n, c in PALETA.items()]
    t = Table(muestras, colWidths=[55 * mm, 80 * mm], rowHeights=17 * mm)
    t.setStyle(TableStyle([("BACKGROUND", (0, i), (0, i), colors.HexColor(c)) for i, c in enumerate(PALETA.values())]
                          + [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("GRID", (0, 0), (0, -1), 2, colors.white)]))
    f += [t, Paragraph("Naranja y gris medidos en el PNG; confirmar con el vector oficial.", E["p"]),
          Paragraph("Tipografía", E["h2"]),
          Paragraph("Manrope Bold · AaBbCc 0123 ÁÉÍÓÚ Ññ", E["h1"]),
          Paragraph("Inter Regular · Texto, documentación e interfaces. ¿Lo confirmaste con el usuario?", E["p"]),
          PageBreak(), h("Iconografía")]
    f += markdown(seccion(leer("identidad/iconografia.md"), "Dirección artística"))
    f += markdown("## Legibilidad\n" + seccion(leer("identidad/iconografia.md"), "Reglas de legibilidad"))
    f += [Paragraph("Emblemas de etapa", E["h2"]), rejilla(piezas[:4], 4, 48 * mm),
          PageBreak(), h("Insignias"), rejilla(piezas[4:], 4, 36 * mm),
          PageBreak(), h("Frases y ceremonia")]
    f += tabla(tablas(leer("comunicacion/frases.md"))[0]) + markdown(leer("comunicacion/ceremonia.md").split("\n", 1)[1].replace(" Ver [frases](frases.md).", ""))
    f += [PageBreak(), h("Piezas físicas")] + tabla(tablas(seccion(leer("entregables.md"), "3. Reconocimientos físicos"))[0])
    f += markdown("No fabricar antes de aprobar las artes maestras.")
    return f


def main():
    SALIDA.mkdir(exist_ok=True)
    guardar("brandbook.pdf", brandbook(), "El Camino: Brandbook")
    guardar("documento-maestro.pdf", markdown(generar()), "El Camino: Documento maestro")
    print("Generados en salida/: brandbook.pdf y documento-maestro.pdf")


if __name__ == "__main__":
    main()
