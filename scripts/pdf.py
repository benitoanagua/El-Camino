#!/usr/bin/env python3
"""Genera los PDF con XeLaTeX: documento maestro, guías, certificado y sistema de marca.

Uso: python3 scripts/pdf.py  (necesita XeLaTeX, ver README)"""
import re

from latex import a_latex, compilar, en_linea
from maestro import RAIZ, generar
from marca import generar_marca


def documento_a4(nombre, titulo, acento, cuerpo):
    partes = titulo.split()
    compilar(nombre, rf"""\documentclass[10pt]{{article}}
\usepackage[a4paper,left=24mm,right=18mm,top=20mm,bottom=18mm]{{geometry}}
\usepackage{{elcamino}}
\pagestyle{{empty}}
\AddToHook{{shipout/foreground}}{{\ifnum\value{{page}}>1 \riel{{carbon}}{{El Camino · {en_linea(titulo)}}}{{\thepage}}\fi}}
\color{{carbon}}
\begin{{document}}
\begin{{tikzpicture}}[remember picture,overlay]
  \fill[carbon] (current page.south west) rectangle (current page.north east);
  \fill[{acento}] ([xshift=24mm]current page.north west) rectangle ++(60mm,-5mm);
\end{{tikzpicture}}
\riel{{marfil}}{{El Camino · Mamaya Tech}}{{}}
\par\vspace*{{55mm}}
{{\condensada\fontsize{{64pt}}{{62pt}}\selectfont\color{{marfil}}\MakeUppercase{{{en_linea(partes[0])}}}\\
\color{{arena}}\MakeUppercase{{{en_linea(" ".join(partes[1:]))}}}\par}}
\vfill
{{\color{{marfil}} Propuesta para aprobación\par Nadie empieza solo.}}
\clearpage
{cuerpo}
\end{{document}}""")


def certificado():
    compilar("certificado", r"""\documentclass{article}
\usepackage[a4paper,landscape,left=30mm,right=20mm,top=25mm,bottom=20mm]{geometry}
\usepackage{elcamino}
\pagestyle{empty}
\begin{document}
\color{marfil}
\begin{tikzpicture}[remember picture,overlay]
  \fill[carbon] (current page.south west) rectangle (current page.north east);
  \fill[arena] ([xshift=30mm]current page.north west) rectangle ++(80mm,-6mm);
  \fill[naranja] ([xshift=30mm]current page.south west) rectangle ++(40mm,3mm);
\end{tikzpicture}
\riel{marfil}{El Camino · Certificado}{}
\titular{marfil}{80pt}{El Camino}
\vspace{12mm}
Mamaya Tech reconoce a\par
\titular{arena}{44pt}{[Nombre]}
por alcanzar\par
\titular{marfil}{32pt}{[Etapa o logro]}
\vfill
Evidencia validada el \textbf{[fecha]} por \textbf{[validadores]}.\hfill Nadie empieza solo.
\end{document}""")


def main():
    contenido = re.sub(r"(?s)^.*?^> Este es el camino\.\s*", "", generar(), count=1, flags=re.M)
    documento_a4("documento-maestro", "Documento maestro", "naranja", a_latex(contenido.replace("# ESTE ES EL CAMINO.", "## Este es el camino.")))
    for nombre, titulo, acento in (("guia-de-uso", "Guía de uso", "azul"),
                                   ("manual-maestro", "Manual del Maestro", "verde")):
        texto = (RAIZ / "plantillas" / f"{nombre}.md").read_text(encoding="utf-8")
        documento_a4(nombre, titulo, acento, r"\clearpage " + a_latex(texto.split("\n", 1)[1]))
    certificado()
    generar_marca()


if __name__ == "__main__":
    main()
