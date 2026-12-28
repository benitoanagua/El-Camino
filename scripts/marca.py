"""Manual de marca de siete capítulos, compuesto con ReportLab."""
import re
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import Frame
from pdf_render import ROOT, story, col

W,H=landscape(A4)
CAP=[("verde","marfil"),("azul","marfil"),("arena","carbon"),("carbon","marfil"),("azul","marfil"),("verde","marfil"),("gris","marfil")]
NAMES=["Estrategia","Voz","Visual","Brandbook","Movimiento","Digital","Activos"]
def header(c,title,idx,bg,ink):
 c.setFillColor(col(bg)); c.rect(0,0,W,H,fill=1,stroke=0)
 c.setFillColor(col("arena" if bg!="arena" else "carbon")); c.rect(20*mm,H-17*mm,55*mm,4*mm,fill=1,stroke=0)
 c.setFillColor(col(ink)); c.setFont("Helvetica-Bold",27); c.drawString(22*mm,H-36*mm,title[:46])
 c.setFont("Helvetica",7); c.drawString(22*mm,12*mm,f"EL CAMINO · SISTEMA DE MARCA · {idx:02d}")
def landscape_art(c,x,y,w,h,bg="arena"):
 c.setFillColor(col(bg)); c.rect(x,y,w,h,fill=1,stroke=0)
 c.setFillColor(col("naranja")); c.circle(x+w*.65,y+h*.7,min(w,h)*.16,fill=1,stroke=0)
 p=c.beginPath(); p.moveTo(x,y); p.lineTo(x+w*.27,y+h*.58); p.lineTo(x+w*.5,y+h*.3); p.lineTo(x+w*.76,y+h*.56); p.lineTo(x+w,y+h*.24); p.lineTo(x+w,y); p.close()
 c.setFillColor(col("gris")); c.drawPath(p,fill=1,stroke=0)
 p=c.beginPath(); p.moveTo(x+w*.2,y); p.curveTo(x+w*.4,y+h*.2,x+w*.72,y+h*.18,x+w*.55,y+h*.5); p.curveTo(x+w*.78,y+h*.2,x+w*.45,y+h*.12,x+w*.48,y); p.close()
 c.setFillColor(col("marfil")); c.drawPath(p,fill=1,stroke=0)
def graphic(c,tag,idx):
 bg,ink=CAP[idx]; header(c,tag.replace("_"," ").upper(),idx+1,bg,ink)
 if "color" in tag:
  keys=["arena","azul","verde","carbon","marfil","naranja","gris"]; bw=(W-40*mm)/7
  for i,k in enumerate(keys):
   c.setFillColor(col(k)); c.rect(20*mm+i*bw,65*mm,bw,90*mm,fill=1,stroke=0)
   c.setFillColor(col("carbon" if k in ("arena","marfil") else "marfil")); c.setFont("Helvetica",7); c.drawCentredString(20*mm+(i+.5)*bw,55*mm,k.title())
 elif "tipografia" in tag:
  c.setFillColor(col(ink)); c.setFont("Helvetica-Bold",74); c.drawString(25*mm,H*.52,"Ag")
  c.setFont("Helvetica",28); c.drawString(W*.48,H*.52,"Ag")
  c.setFont("Helvetica",11); c.drawString(25*mm,H*.38,"Barlow Condensed ExtraBold · Inter")
 else:
  landscape_art(c,W*.57,45*mm,W*.35,H*.62)
  c.setFillColor(col(ink)); c.setFont("Helvetica-Bold",32); c.drawString(25*mm,H*.52,"EL CAMINO")
  c.setFont("Helvetica",10); c.drawString(25*mm,H*.43,"Camino · horizonte · arco")
def generar_marca():
 files=sorted((ROOT/"marca").glob("*.md"))
 if len(files)!=7: raise SystemExit(f"Se esperaban 7 capítulos en marca/ y hay {len(files)}")
 out=ROOT/"salida"/"sistema-de-marca.pdf"; c=canvas.Canvas(str(out),pagesize=landscape(A4)); c.setTitle("El Camino · Sistema de marca")
 header(c,"EL CAMINO · SISTEMA DE MARCA",1,"carbon","marfil"); landscape_art(c,W*.62,0,W*.38,H); c.showPage()
 header(c,"CONTENIDO",2,"azul","marfil")
 for i,n in enumerate(NAMES):
  c.setFillColor(col("marfil")); c.setFont("Helvetica-Bold",18); c.drawString(25*mm,H-55*mm-i*17*mm,f"{i+1:02d}  {n}")
 c.showPage()
 for i,path in enumerate(files):
  lines=path.read_text(encoding="utf-8").splitlines(); title=lines[0].lstrip("# ").strip() if lines else NAMES[i]
  header(c,title,3+i*2,*CAP[i]); c.setFillColor(col(CAP[i][1])); c.setFont("Helvetica",10)
  if len(lines)>1: c.drawString(22*mm,H-70*mm,lines[1][:120])
  c.showPage()
  sections=re.split(r"(?m)(?=^## |^<!-- pagina:)", "\\n".join(lines[2:]))
  for section in sections:
   section=section.strip()
   if not section: continue
   m=re.match(r"<!-- pagina: ([\\w-]+) -->",section)
   if m: graphic(c,m.group(1),i); c.showPage(); continue
   header(c,title,4+i*2,*CAP[i])
   frame=Frame(22*mm,20*mm,W-44*mm,H-52*mm,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
   frame.addFromList(story(section),c); c.showPage()
 header(c,"ESTE ES EL CAMINO",99,"azul","marfil"); landscape_art(c,W*.62,0,W*.38,H,"azul"); c.showPage(); c.save()
 print("Generado salida/sistema-de-marca.pdf")
if __name__=="__main__": generar_marca()
