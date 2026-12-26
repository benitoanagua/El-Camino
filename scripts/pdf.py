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
from reportlab.platypus import Flowable, LongTable, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle, KeepTogether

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
    "h1": estilo("h1", fontName="Manrope-Bold", fontSize=22, leading=28, textColor=CARBON, spaceBefore=19, spaceAfter=13, keepWithNext=True, borderColor=colors.HexColor("#C8A477"), borderWidth=0, borderPadding=(0, 0, 0, 0)),
    "h2": estilo("h2", fontName="Manrope-Bold", fontSize=15, leading=21, textColor=colors.HexColor("#176477"), spaceBefore=16, spaceAfter=8, keepWithNext=True),
    "h3": estilo("h3", fontName="Manrope-Bold", fontSize=12, leading=17, textColor=colors.HexColor("#334646"), spaceBefore=10, spaceAfter=5, keepWithNext=True),
    "p": estilo("p", fontSize=10, leading=15, spaceAfter=6),
    "li": estilo("li", fontSize=9.8, leading=14.5, leftIndent=14, bulletIndent=2, spaceAfter=4),
    "celda": estilo("celda", fontSize=8.6, leading=12.2, spaceAfter=0, splitLongWords=0),
    "pie": estilo("pie", fontSize=7.2, leading=9, alignment=1),
    "portada": estilo("portada", fontName="Manrope-Bold", fontSize=35, leading=42, textColor=CARBON, alignment=0, spaceAfter=12),
    "bajada": estilo("bajada", fontSize=12.5, leading=19, textColor=colors.HexColor("#334646"), spaceAfter=12),
}



class PortadaEditorial(Flowable):
    """Portada vectorial sobria: firma, jerarquía tipográfica y paisaje conceptual."""
    def __init__(self):
        super().__init__()
        self.width = A4[0] - 42 * mm
        self.height = 145 * mm

    def wrap(self, availWidth, availHeight):
        return self.width, self.height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height
        panel = 58 * mm
        c.saveState()
        c.setFillColor(CARBON)
        c.rect(0, 0, panel, h, stroke=0, fill=1)
        c.setFillColor(MARFIL)
        c.rect(panel, 0, w - panel, h, stroke=0, fill=1)
        c.setFillColor(colors.HexColor("#F5821F"))
        c.rect(12 * mm, h - 18 * mm, 11 * mm, 1.1 * mm, stroke=0, fill=1)
        c.setFillColor(MARFIL)
        c.setFont("Inter-Bold", 7.2)
        c.drawString(12 * mm, h - 27 * mm, "MAMAYA TECH")
        c.setFont("Inter-Regular", 6.2)
        c.drawString(12 * mm, h - 32 * mm, "PROGRAMA INTERNO")
        c.setFont("Manrope-Bold", 21)
        c.drawString(12 * mm, h - 58 * mm, "EL")
        c.drawString(12 * mm, h - 70 * mm, "CAMINO")
        c.setStrokeColor(colors.HexColor("#64706D"))
        c.setLineWidth(.55)
        c.line(12 * mm, 29 * mm, panel - 12 * mm, 29 * mm)
        c.setFillColor(MARFIL)
        c.setFont("Inter-Regular", 7)
        c.drawString(12 * mm, 21 * mm, "NADIE EMPIEZA SOLO.")
        x = panel + 13 * mm
        c.setFillColor(colors.HexColor("#287653"))
        c.setFont("Inter-Bold", 7.2)
        c.drawString(x, h - 21 * mm, "DOCUMENTO INSTITUCIONAL  /  01")
        c.setFillColor(CARBON)
        c.setFont("Manrope-Bold", 31)
        c.drawString(x, h - 48 * mm, "Documento")
        c.drawString(x, h - 62 * mm, "maestro")
        c.setFillColor(colors.HexColor("#334646"))
        c.setFont("Inter-Regular", 9)
        c.drawString(x, h - 77 * mm, "Programa de desarrollo, reconocimiento")
        c.drawString(x, h - 83 * mm, "y transferencia de conocimiento")
        c.setFont("Inter-Bold", 7.1)
        c.drawString(x, h - 91 * mm, f"VERSIÓN {VERSION}  ·  PROPUESTA PARA APROBACIÓN")
        c.setFillColor(colors.HexColor("#C8A477"))
        c.circle(w - 28 * mm, 27 * mm, 15 * mm, stroke=0, fill=1)
        p = c.beginPath()
        p.moveTo(panel, 0)
        p.lineTo(panel, 28 * mm)
        p.lineTo(w - 63 * mm, 50 * mm)
        p.lineTo(w - 36 * mm, 23 * mm)
        p.lineTo(w - 14 * mm, 34 * mm)
        p.lineTo(w - 14 * mm, 0)
        p.close()
        c.setFillColor(colors.HexColor("#334646"))
        c.drawPath(p, stroke=0, fill=1)
        p = c.beginPath()
        p.moveTo(w - 48 * mm, 0)
        p.curveTo(w - 18 * mm, 9 * mm, w - 60 * mm, 18 * mm, w - 40 * mm, 37 * mm)
        p.curveTo(w - 68 * mm, 21 * mm, w - 55 * mm, 10 * mm, w - 72 * mm, 0)
        p.close()
        c.setFillColor(MARFIL)
        c.drawPath(p, stroke=0, fill=1)
        c.restoreState()

def linea(t):
    t = escape(t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)


def tabla(filas):
    """Tabla editorial con columnas proporcionadas y texto sin cortes arbitrarios."""
    n = len(filas[0])
    ancho = A4[0] - 42 * mm
    largos = []
    for i in range(n):
        muestras = [len(re.sub(r"[*_]", "", f[i])) for f in filas]
        largos.append(max(12, min(42, max(muestras, default=12))))
    minimo = [ancho * .11 for _ in range(n)]
    pesos = [max(1, v) for v in largos]
    disponible = ancho - sum(minimo)
    col_widths = [m + disponible * p / sum(pesos) for m, p in zip(minimo, pesos)]
    celdas = []
    for ri, fila in enumerate(filas):
        estilo_celda = estilo(
            f"tabla_{ri}", fontName="Inter-Bold" if ri == 0 else "Inter-Regular",
            fontSize=8.6, leading=12.2, textColor=MARFIL if ri == 0 else CARBON,
            spaceAfter=0, splitLongWords=0
        )
        celdas.append([Paragraph(linea(c), estilo_celda) for c in fila])
    t = LongTable(celdas, colWidths=col_widths, repeatRows=1, hAlign="LEFT")
    reglas = [
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#334646")),
        ("LINEBELOW", (0, 0), (-1, 0), 1.1, colors.HexColor("#C8A477")),
        ("LINEBELOW", (0, 1), (-1, -1), .35, colors.HexColor("#D8CCB9")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, 0), 9),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 9),
        ("TOPPADDING", (0, 1), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 7),
    ]
    for ri in range(1, len(filas)):
        if ri % 2 == 0:
            reglas.append(("BACKGROUND", (0, ri), (-1, ri), colors.HexColor("#EEE9DF")))
    t.setStyle(TableStyle(reglas))
    return [t, Spacer(1, 9)]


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
    if doc.page > 1:
        lienzo.setFillColor(colors.HexColor("#C8A477"))
        lienzo.rect(21 * mm, A4[1] - 13 * mm, 16 * mm, 1.1 * mm, stroke=0, fill=1)
        lienzo.setFillColor(colors.HexColor("#334646"))
        lienzo.setFont("Inter-Bold", 7)
        lienzo.drawString(42 * mm, A4[1] - 13.5 * mm, "EL CAMINO  /  DOCUMENTO MAESTRO")
        lienzo.setStrokeColor(colors.HexColor("#D8CCB9"))
        lienzo.setLineWidth(.4)
        lienzo.line(21 * mm, A4[1] - 16 * mm, A4[0] - 21 * mm, A4[1] - 16 * mm)
        lienzo.setFillColor(colors.HexColor("#334646"))
        lienzo.setFont("Inter-Regular", 7.2)
        lienzo.drawString(21 * mm, 10 * mm, f"EL CAMINO  ·  VERSIÓN {VERSION}  ·  PROPUESTA PARA APROBACIÓN")
        lienzo.drawRightString(A4[0] - 21 * mm, 10 * mm, f"{doc.page:02d}")
    lienzo.restoreState()


def guardar(nombre, flujo, titulo):
    doc = SimpleDocTemplate(str(SALIDA / nombre), pagesize=A4, title=titulo, author="Mamaya Tech",
                            leftMargin=21 * mm, rightMargin=21 * mm, topMargin=23 * mm, bottomMargin=21 * mm)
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
    portada = [Spacer(1, 15 * mm), PortadaEditorial(), Spacer(1, 15 * mm),
               Paragraph("Nadie empieza solo.", estilo("cierre_portada", fontName="Manrope-Bold", fontSize=20, leading=27, textColor=colors.HexColor("#287653"))),
               Spacer(1, 2 * mm),
               Paragraph("El conocimiento que se comparte protege la operación.", estilo("portada_frase", fontSize=9.5, leading=14, textColor=colors.HexColor("#334646"))),
               PageBreak()]
    contenido = re.sub(r"(?s)^.*?^> Este es el camino\.\s*", "", generar(), count=1, flags=re.M)
    guardar("documento-maestro.pdf", portada + markdown(contenido), "El Camino: Documento maestro")
    print("Generado salida/documento-maestro.pdf")


if __name__ == "__main__":
    main()
