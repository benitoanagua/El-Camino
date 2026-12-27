#!/usr/bin/env python3
"""Genera salida/bitacora.xlsx y salida/presentacion-direccion.pptx.

Uso: pip install -r requirements.txt && python3 scripts/entregables.py"""
import re

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

from maestro import RAIZ, VERSION, colores

SALIDA = RAIZ / "salida"
PALETA = {k: v.lstrip("#") for k, v in colores().items()}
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
        celda.font = Font(name="Arial", bold=True, color=PALETA["Marfil"])
        celda.fill = PatternFill("solid", fgColor=PALETA["Gris Mamaya"])
        celda.alignment = Alignment(wrap_text=True, vertical="center")
        hoja.column_dimensions[get_column_letter(i)].width = ancho
    hoja.freeze_panes = "B2"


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
    ayuda.column_dimensions["A"].width = 100
    libro.save(SALIDA / "bitacora.xlsx")


def presentacion():
    bloques = re.split(r"(?m)^## ", leer("comunicacion/presentacion-direccion.md"))
    titulo, bajada = bloques[0].lstrip("# ").strip().split("\n", 1)
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(13.333), Inches(7.5)

    def color(nombre):
        return RGBColor.from_string(PALETA[nombre])

    def escribir(marco, texto, tam, tinta="Carbón", negrita=False):
        marco.text = texto
        for p in marco.paragraphs:
            p.font.name, p.font.size, p.font.bold = "Arial", Pt(tam), negrita
            p.font.color.rgb = color(tinta)
            p.space_after = Pt(14)

    def lamina(diseno, fondo):
        nueva = deck.slides.add_slide(deck.slide_layouts[diseno])
        nueva.background.fill.solid()
        nueva.background.fill.fore_color.rgb = color(fondo)
        return nueva

    def ubicar(forma, x, y, ancho, alto):
        forma.left, forma.top, forma.width, forma.height = map(Inches, (x, y, ancho, alto))

    portada = lamina(0, "Carbón")
    cabeza, sub = portada.shapes.title, portada.placeholders[1]
    ubicar(cabeza, 1, 2, 11.3, 1.6)
    ubicar(sub, 1, 3.9, 11.3, 1.4)
    escribir(cabeza.text_frame, titulo, 60, "Marfil", True)
    escribir(sub.text_frame, f"{bajada.strip()}\nMamaya Tech · versión {VERSION}", 22, "Marfil")

    for bloque in bloques[1:]:
        nombre, _, cuerpo = bloque.partition("\n")
        hoja = lamina(1, "Marfil")
        cabeza, texto = hoja.shapes.title, hoja.placeholders[1]
        ubicar(cabeza, .8, .5, 11.7, 1.2)
        ubicar(texto, .8, 2.1, 11.7, 4.6)
        escribir(cabeza.text_frame, nombre, 36, "Carbón", True)
        escribir(texto.text_frame, "\n".join(l[2:] for l in cuerpo.split("\n") if l.startswith("- ")), 24)
    deck.save(SALIDA / "presentacion-direccion.pptx")


if __name__ == "__main__":
    SALIDA.mkdir(exist_ok=True)
    bitacora()
    presentacion()
    print("Generados salida/bitacora.xlsx y salida/presentacion-direccion.pptx")
