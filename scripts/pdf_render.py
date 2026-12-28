"""Renderizado editorial de El Camino con ReportLab."""
import json, re
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem

ROOT=Path(__file__).resolve().parent.parent
TOK=json.loads((ROOT/"identidad/tokens.json").read_text(encoding="utf-8"))
RAW=TOK["color"]
HEX={"arena":RAW["stage"]["iniciado"],"azul":RAW["stage"]["aprendiz"],"verde":RAW["stage"]["guardian"],
"carbon":RAW["stage"]["maestro"],"marfil":RAW["surface"]["canvas"],"blanco":RAW["surface"]["paper"],
"naranja":RAW["brand"]["accent"],"gris":RAW["brand"]["signature"],"linea":RAW["line"]["subtle"]}
def col(k): return colors.HexColor(HEX.get(k,k))
BODY="Helvetica"; BOLD="Helvetica-Bold"; DISPLAY="Helvetica-Bold"
for f in (ROOT/"identidad/fuentes").glob("*.ttf"):
 n=f.name.lower()
 try:
  if "inter" in n and ("regular" in n or "400" in n): pdfmetrics.registerFont(TTFont("Inter",str(f))); BODY="Inter"
  if "inter" in n and ("bold" in n or "700" in n): pdfmetrics.registerFont(TTFont("Inter-Bold",str(f))); BOLD="Inter-Bold"
  if "barlow" in n and ("extrabold" in n or "extra-bold" in n or "800" in n): pdfmetrics.registerFont(TTFont("BarlowExtra",str(f))); DISPLAY="BarlowExtra"
 except Exception: pass
S=getSampleStyleSheet()
S.add(ParagraphStyle("BodyEC",parent=S["BodyText"],fontName=BODY,fontSize=9,leading=13,textColor=col("carbon"),spaceAfter=5))
S.add(ParagraphStyle("H1EC",parent=S["Heading1"],fontName=DISPLAY,fontSize=24,leading=27,textColor=col("carbon"),spaceBefore=12,spaceAfter=8))
S.add(ParagraphStyle("H2EC",parent=S["Heading2"],fontName=DISPLAY,fontSize=17,leading=20,textColor=col("azul"),spaceBefore=9,spaceAfter=5))
S.add(ParagraphStyle("H3EC",parent=S["Heading3"],fontName=BOLD,fontSize=11,leading=14,textColor=col("gris"),spaceBefore=7,spaceAfter=4))
S.add(ParagraphStyle("CellEC",parent=S["BodyEC"],fontSize=7,leading=9))
S.add(ParagraphStyle("HeadEC",parent=S["CellEC"],fontName=BOLD,textColor=col("marfil")))
def md_inline(s):
 s=escape(s.strip())
 s=re.sub(r"\\*\\*(.+?)\\*\\*",r"<b>\\1</b>",s)
 s=re.sub(r"(?<!\\*)\\*([^*]+)\\*(?!\\*)",r"<i>\\1</i>",s)
 s=re.sub(r"`([^`]+)`",r"<font name='Courier'>\\1</font>",s)
 s=re.sub(r"\\[([^\\]]+)\\]\\(([^)]+)\\)",r"<link href='\\2' color='#176477'><u>\\1</u></link>",s)
 return s
def story(md):
 out=[]; table=[]; bullets=[]
 def flush():
  nonlocal table,bullets
  if table:
   rows=[]
   for line in table:
    cells=[x.strip() for x in line.strip("|").split("|")]
    if all(re.fullmatch(r":?-{2,}:?",x) for x in cells): continue
    rows.append(cells)
   if rows:
    n=max(map(len,rows)); data=[]
    for i,row in enumerate(rows):
     row+=[""]*(n-len(row)); data.append([Paragraph(md_inline(x),S["HeadEC" if i==0 else "CellEC"]) for x in row])
    t=Table(data,repeatRows=1,hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),col("gris")),("ROWBACKGROUNDS",(0,1),(-1,-1),[col("blanco"),col("marfil")]),("GRID",(0,0),(-1,-1),.35,col("linea")),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    out.extend([Spacer(1,4),t,Spacer(1,7)])
   table=[]
  if bullets:
   out.append(ListFlowable([ListItem(Paragraph(md_inline(x),S["BodyEC"])) for x in bullets],bulletType="bullet",leftIndent=15))
   bullets=[]
 for raw in md.splitlines()+[""]:
  line=raw.strip()
  if line.startswith("|"): table.append(line); continue
  flush()
  if not line or line in ("---","***"): continue
  if line.startswith("#"):
   n=min(len(line)-len(line.lstrip("#")),3); out.append(Paragraph(md_inline(line.lstrip("# ")),S[f"H{n}EC"]))
  elif re.match(r"^[-*] ",line): bullets.append(line[2:])
  elif re.match(r"^\\d+[.)] ",line): bullets.append(re.sub(r"^\\d+[.)] ","",line))
  elif line.startswith(">"): out.append(Paragraph(md_inline(line.lstrip("> ")),S["BodyEC"]))
  else: out.append(Paragraph(md_inline(line),S["BodyEC"]))
 flush(); return out
