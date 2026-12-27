#!/usr/bin/env python3
"""Genera la Bitácora (xlsx), la presentación para dirección (pptx) y las fichas (docx).

Uso: pip install -r requirements.txt && python3 scripts/entregables.py"""
import re

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt as Punto, RGBColor as Color

from maestro import RAIZ, VERSION
from office import PALETA, TEXTO, TITULO

SALIDA = RAIZ / "salida"
FICHAS = ["plantillas/certificado", "plantillas/ficha-evidencia", "plantillas/ficha-evaluacion", "plantillas/ficha-mentoria",
          "plantillas/documento-biblioteca", "implementacion/informe-piloto", "implementacion/revision-anual"]
FILAS = 500
ETAPAS = ["Iniciado", "Aprendiz", "Guardián", "Maestro"]
ESTADOS = ["borrador", "enviada", "observada", "validada"]


def leer(ruta):
    return (RAIZ / ruta).read_text(encoding="utf-8")


def logros():
    """Nombres de los logros según las tablas de programa/03-logros.md."""
    fichas = leer("programa/03-logros.md").split("## Competencias")[0]
    nombres = [n.strip() for n in re.findall(r"(?m)^\| ([^|(]+?) \([^|]*\|", fichas)]
    if len(nombres) != 10:
        raise SystemExit(f"Se esperaban 10 logros y hay {len(nombres)}")
    return nombres


def cabecera(hoja, valores, ancho=18):
    hoja.append(valores)
    for i, celda in enumerate(hoja[1], 1):
        celda.font = Font(name=TITULO, size=12, bold=True, color=PALETA["Marfil"])
        celda.fill = PatternFill("solid", fgColor=PALETA["Carbón"])
        celda.alignment = Alignment(wrap_text=True, vertical="center")
        hoja.column_dimensions[get_column_letter(i)].width = ancho
    hoja.freeze_panes = "B2"
    hoja.row_dimensions[1].height = 34
    hoja.sheet_view.showGridLines = True
    hoja.sheet_properties.tabColor = PALETA["Arena"]


def bitacora():
    nombres = logros()
    columnas = leer("plantillas/bitacora.csv").strip().split(",")
    libro = Workbook()
    hoja = libro.active
    hoja.title = "Bitácora"
    cabecera(hoja, columnas)
    hoja.auto_filter.ref = f"A1:{get_column_letter(len(columnas))}{FILAS}"

    for campo, opciones in (("etapa", ETAPAS), ("logro", ["Requisito de Iniciado", *nombres]), ("estado", ESTADOS)):
        lista = DataValidation(type="list", formula1=f'"{",".join(opciones)}"', allow_blank=True,
                               showErrorMessage=True, error="Elige un valor de la lista.")
        letra = get_column_letter(columnas.index(campo) + 1)
        lista.add(f"{letra}2:{letra}{FILAS}")
        hoja.add_data_validation(lista)

    resumen = libro.create_sheet("Avance")
    cabecera(resumen, ["integrante", *nombres, "Aprendiz (de 6)", "Guardián (de 4)"], 16)
    quien, que, estado = (f"'Bitácora'!${c}$2:${c}${FILAS}" for c in
                          (get_column_letter(columnas.index(n) + 1) for n in ("integrante", "logro", "estado")))
    for fila in range(2, 32):
        for col in range(2, 12):
            titulo = f"{get_column_letter(col)}$1"
            resumen.cell(fila, col, f'=IF($A{fila}="","",IF(COUNTIFS({quien},$A{fila},{que},{titulo},{estado},"validada")>0,1,0))')
        resumen.cell(fila, 12, f'=IF($A{fila}="","",SUM(B{fila}:G{fila}))')
        resumen.cell(fila, 13, f'=IF($A{fila}="","",SUM(H{fila}:K{fila}))')

    ayuda = libro.create_sheet("Instrucciones")
    for linea in ("Bitácora: una fila por logro presentado.",
                  "Avance: escribe el nombre en la columna A, igual que en la Bitácora; el resto se calcula.",
                  "Ejemplo: integrante «Persona de ejemplo», etapa «Aprendiz», logro «Lectura», estado «enviada».",
                  "No registrar contraseñas, códigos de aprobación ni datos personales de clientes."):
        ayuda.append([linea])
    ayuda.insert_rows(1)
    ayuda["A1"] = "EL CAMINO · BITÁCORA"
    for fila in ayuda.iter_rows():
        fila[0].font = Font(name=TEXTO, size=11, color=PALETA["Carbón"])
        fila[0].alignment = Alignment(wrap_text=True, vertical="center")
    ayuda["A1"].font = Font(name=TITULO, size=28, bold=True, color=PALETA["Marfil"])
    ayuda["A1"].fill = PatternFill("solid", fgColor=PALETA["Carbón"])
    ayuda.row_dimensions[1].height = 48
    ayuda.sheet_view.showGridLines = False
    ayuda.column_dimensions["A"].width = 100
    libro.save(SALIDA / "bitacora.xlsx")


def presentacion():
    bloques = re.split(r"(?m)^## ", leer("comunicacion/presentacion-direccion.md"))
    titulo, bajada = bloques[0].lstrip("# ").strip().split("\n", 1)
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(13.333), Inches(7.5)

    def color(nombre):
        return RGBColor.from_string(PALETA[nombre])

    def escribir(marco, texto, tam, tinta, fuente=TEXTO):
        marco.word_wrap = True
        marco.text = texto
        for p in marco.paragraphs:
            p.alignment, p.space_after = 1, Pt(18)  # 1: izquierda
            p.font.name, p.font.size, p.font.bold = fuente, Pt(tam), fuente == TITULO
            p.font.color.rgb = color(tinta)

    def ubicar(forma, x, y, ancho, alto):
        forma.left, forma.top, forma.width, forma.height = (Inches(v) for v in (x, y, ancho, alto))

    def barra(hoja, x, y, ancho, alto, nombre):
        forma = hoja.shapes.add_shape(1, *(Inches(v) for v in (x, y, ancho, alto)))
        forma.fill.solid()
        forma.fill.fore_color.rgb = color(nombre)
        forma.line.fill.background()

    def lamina(diseno, fondo, tinta, acento, folio):
        hoja = deck.slides.add_slide(deck.slide_layouts[diseno])
        hoja.background.fill.solid()
        hoja.background.fill.fore_color.rgb = color(fondo)
        barra(hoja, 1, 0, 2.6, .14, acento)
        barra(hoja, .5, .3, .01, 6.9, tinta)
        riel = hoja.shapes.add_textbox(0, 0, 1, 1)
        ubicar(riel, -3.15, 3.55, 6.8, .4)
        riel.rotation = 270
        escribir(riel.text_frame, f"El Camino · Versión {VERSION} · {folio:02d}", 9, tinta)
        return hoja

    portada = lamina(0, "Carbón", "Marfil", "Arena", 1)
    cabeza, sub = portada.shapes.title, portada.placeholders[1]
    ubicar(cabeza, 1, 1.6, 11.3, 2.2)
    ubicar(sub, 1, 4.6, 11.3, 1.6)
    escribir(cabeza.text_frame, titulo.upper(), 110, "Marfil", TITULO)
    escribir(sub.text_frame, f"{bajada.strip()}\nMamaya Tech", 24, "Arena")

    for n, bloque in enumerate(bloques[1:], 2):
        nombre, _, cuerpo = bloque.partition("\n")
        cierre = n == len(bloques)
        fondo, tinta, acento = ("Azul", "Marfil", "Arena") if cierre else ("Marfil", "Carbón", "Verde")
        hoja = lamina(1, fondo, tinta, acento, n)
        cabeza, texto = hoja.shapes.title, hoja.placeholders[1]
        ubicar(cabeza, 1, .6, 4.2, 3)
        ubicar(texto, 5.8, .9, 6.7, 5.8)
        escribir(cabeza.text_frame, nombre.upper(), 54, tinta, TITULO)
        escribir(texto.text_frame, "\n".join(l[2:] for l in cuerpo.split("\n") if l.startswith("- ")), 24, tinta)
    deck.save(SALIDA / "presentacion-direccion.pptx")


def sombrear(celda, nombre):
    fondo = OxmlElement("w:shd")
    fondo.set(qn("w:val"), "clear")
    fondo.set(qn("w:fill"), PALETA[nombre])
    celda._tc.get_or_add_tcPr().append(fondo)


def formato(run, tam=10, tinta="Carbón", fuente=TEXTO, negrita=False):
    run.font.name, run.font.size, run.font.bold = fuente, Punto(tam), negrita
    run.font.color.rgb = Color.from_string(PALETA[tinta])


def ficha(ruta):
    """Convierte una plantilla Markdown en un formulario de Word."""
    doc = Document()
    hoja = doc.sections[0]
    hoja.page_width, hoja.page_height = Mm(210), Mm(297)
    hoja.left_margin, hoja.right_margin, hoja.top_margin, hoja.bottom_margin = Mm(22), Mm(18), Mm(18), Mm(18)
    formato(hoja.header.paragraphs[0].add_run(f"EL CAMINO  ·  VERSIÓN {VERSION}"), 8, "Gris Mamaya")
    normal = doc.styles["Normal"].font
    normal.name, normal.size = TEXTO, Punto(10)
    filas = []
    for linea in leer(f"{ruta}.md").split("\n") + [""]:
        if linea.startswith("|"):
            celdas = [c.strip() for c in linea.strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in celdas):
                filas.append(celdas)
            continue
        if filas:
            tabla = doc.add_table(rows=len(filas), cols=len(filas[0]), style="Table Grid")
            for i, fila in enumerate(filas):
                tabla.rows[i].height = Mm(7 if i == 0 else 10)
                for j, valor in enumerate(fila):
                    celda = tabla.cell(i, j)
                    formato(celda.paragraphs[0].add_run(valor), 10, "Marfil" if i == 0 else "Carbón", negrita=i == 0)
                    if i == 0 or j == 0:
                        sombrear(celda, "Carbón" if i == 0 else "Marfil")
            doc.add_paragraph()
            filas = []
        texto = linea.strip().replace("**", "")
        texto = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", texto)
        if not texto:
            continue
        nivel = len(texto) - len(texto.lstrip("#"))
        if nivel:
            parrafo = doc.add_heading(level=nivel)
            nombre = texto.lstrip("# ")
            formato(parrafo.add_run(nombre.upper() if nivel == 1 else nombre),
                    30 if nivel == 1 else 15, "Carbón" if nivel == 1 else "Azul", TITULO, True)
        else:
            estilo = "List Bullet" if texto.startswith("- ") else None
            formato(doc.add_paragraph(style=estilo).add_run(texto.removeprefix("- ").replace("[ ]", "☐")))
    doc.save(SALIDA / f"{ruta.split('/')[1]}.docx")


if __name__ == "__main__":
    SALIDA.mkdir(exist_ok=True)
    bitacora()
    presentacion()
    for ruta in FICHAS:
        ficha(ruta)
    print(f"Generados en salida/: bitacora.xlsx, presentacion-direccion.pptx y {len(FICHAS)} fichas .docx")
