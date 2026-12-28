#!/usr/bin/env python3
"""Genera todos los PDF de El Camino con ReportLab, sin ejecutables externos."""
import re
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from maestro import RAIZ, generar
from pdf_render import story, S, col

OUT=RAIZ/"salida"
def doc_pdf(name,title,body):
 p=OUT/f"{name}.pdf"
 d=SimpleDocTemplate(str(p),pagesize=A4,leftMargin=24*mm,rightMargin=18*mm,topMargin=20*mm,bottomMargin=18*mm,title=title,author="Mamaya Tech")
 content=[Paragraph(title,S["H1EC"]),Spacer(1,5*mm),*story(body)]
 def furniture(c,doc):
  c.saveState(); w,h=A4
  c.setStrokeColor(col("linea")); c.line(18*mm,13*mm,18*mm,h-13*mm)
  c.setFillColor(col("gris")); c.setFont("Helvetica",7); c.drawRightString(w-16*mm,10*mm,str(doc.page)); c.restoreState()
 d.build(content,onFirstPage=furniture,onLaterPages=furniture)
 print(f"Generado salida/{name}.pdf")
def certificado():
 p=OUT/"certificado.pdf"; c=canvas.Canvas(str(p),pagesize=landscape(A4)); w,h=landscape(A4)
 c.setFillColor(col("carbon")); c.rect(0,0,w,h,fill=1,stroke=0)
 c.setFillColor(col("arena")); c.rect(30*mm,h-32*mm,80*mm,6*mm,fill=1,stroke=0)
 c.setFillColor(col("marfil")); c.setFont("Helvetica-Bold",48); c.drawString(30*mm,h-78*mm,"EL CAMINO")
 c.setFont("Helvetica",15); c.drawString(30*mm,h-105*mm,"Mamaya Tech reconoce a")
 c.setFillColor(col("arena")); c.setFont("Helvetica-Bold",30); c.drawString(30*mm,h-132*mm,"[Nombre]")
 c.setFillColor(col("marfil")); c.setFont("Helvetica",13); c.drawString(30*mm,h-151*mm,"por alcanzar [Etapa o logro]")
 c.setFont("Helvetica",9); c.drawString(30*mm,25*mm,"Evidencia validada el [fecha] por [validadores].")
 c.save(); print("Generado salida/certificado.pdf")
def main():
 OUT.mkdir(exist_ok=True)
 body=re.sub(r"(?s)^.*?^> Este es el camino\\.\\s*","",generar(),count=1,flags=re.M).replace("# ESTE ES EL CAMINO.","## Este es el camino.")
 doc_pdf("documento-maestro","Documento maestro",body)
 for n,t in (("guia-de-uso","Guía de uso"),("manual-maestro","Manual del Maestro")):
  raw=(RAIZ/"plantillas"/f"{n}.md").read_text(encoding="utf-8")
  doc_pdf(n,t,raw.split("\\n",1)[-1])
 certificado()
 from marca import generar_marca
 generar_marca()
if __name__=="__main__": main()
