#!/usr/bin/env python3
"""Genera salida/sistema-de-marca.pdf (16:9) desde marca/*.md. No necesita IA ni internet.

Uso: pip install -r requirements.txt && python3 scripts/marca.py

En marca/*.md: "# Título" abre una parte, la línea siguiente es su bajada, cada "## " es una
página y "<!-- pagina: nombre -->" inserta una página gráfica (ver GRAFICAS).
"""
import re

from reportlab.lib import colors
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import KeepInFrame, Paragraph, Spacer, Table, TableStyle

from maestro import RAIZ, VERSION
from pdf import ID, LOGO, SALIDA, PALETA, estilo, iconos, linea, tablas

W, H = 960, 540
C = {k: colors.HexColor(v) for k, v in PALETA.items()}
CARBON, MARFIL, NARANJA, ARENA = C["Carbón"], C["Marfil"], C["Naranja Mamaya"], C["Arena"]
AZUL, VERDE, GRIS, BLANCO = C["Azul"], C["Verde"], C["Gris Mamaya"], colors.white
LINEA, FILA = colors.HexColor("#D8CCB9"), colors.HexColor("#EEE9DF")
ETAPAS = [("Iniciado", ARENA), ("Aprendiz", AZUL), ("Guardián", VERDE), ("Maestro", CARBON)]
FONDOS = [VERDE, AZUL, GRIS, CARBON, AZUL, VERDE, GRIS]

lz = None  # lienzo
pagina = 0
partes = []


def texto(x, y, t, tam=12, fuente="Inter-Regular", color=CARBON, alin="l"):
    lz.setFont(fuente, tam)
    lz.setFillColor(color)
    {"l": lz.drawString, "c": lz.drawCentredString, "r": lz.drawRightString}[alin](x, y, t)


def caja(x, y, w, h, color, r=0):
    lz.setFillColor(color)
    lz.roundRect(x, y, w, h, r, stroke=0, fill=1)


def parrafo(x, arriba, w, t, tam=12, color=CARBON, fuente="Inter-Regular"):
    p = Paragraph(linea(t), estilo("x", fontName=fuente, fontSize=tam, leading=tam * 1.4, textColor=color))
    _, h = p.wrap(w, H)
    p.drawOn(lz, x, arriba - h)
    return arriba - h


def titular(x, y, t, ancho, tam, color):
    """Título que baja de tamaño o se parte en líneas hasta caber en el ancho."""
    palabras, lineas = t.split(), [""]
    for p in palabras:
        prueba = f"{lineas[-1]} {p}".strip()
        if stringWidth(prueba, "Manrope-Bold", tam) > ancho and lineas[-1]:
            lineas.append(p)
        else:
            lineas[-1] = prueba
    for i, l in enumerate(lineas):
        texto(x, y - i * tam * 1.12, l, tam, "Manrope-Bold", color)
    return y - len(lineas) * tam * 1.12


def paisaje(x, y, w, h, cielo):
    """Símbolo en grande: cielo, sol, montañas y camino (boceto vectorial)."""
    lz.saveState()
    r = lz.beginPath()
    r.rect(x, y, w, h)
    lz.clipPath(r, stroke=0)
    caja(x, y, w, h, cielo)
    lz.setFillColor(NARANJA)
    lz.circle(x + w * .62, y + h * .58, w * .17, stroke=0, fill=1)
    for color, puntos in ((GRIS, [(0, .38), (.28, .66), (.5, .4), (.76, .6), (1, .36)]),
                          (CARBON, [(0, .24), (.22, .36), (.55, .5), (.8, .3), (1, .4)])):
        p = lz.beginPath()
        p.moveTo(x, y)
        for a, b in puntos:
            p.lineTo(x + w * a, y + h * b)
        p.lineTo(x + w, y)
        p.close()
        lz.setFillColor(color)
        lz.drawPath(p, stroke=0, fill=1)
    p = lz.beginPath()
    p.moveTo(x + w * .2, y)
    p.curveTo(x + w * .75, y + h * .16, x + w * .3, y + h * .24, x + w * .55, y + h * .48)
    p.curveTo(x + w * .4, y + h * .24, x + w * .95, y + h * .18, x + w * .55, y)
    p.close()
    lz.setFillColor(MARFIL)
    lz.drawPath(p, stroke=0, fill=1)
    lz.restoreState()


def lockup(x, y, alto, color=CARBON):
    """Logotipo provisional de El Camino."""
    paisaje(x, y, alto, alto, ARENA)
    tam = alto * .62
    texto(x + alto * 1.25, y + alto * .28, "EL CAMINO", tam, "Manrope-Bold", color)
    return alto * 1.25 + stringWidth("EL CAMINO", "Manrope-Bold", tam)


def logo_mamaya(x, y, ancho, fondo=True):
    alto = ancho * 47 / 332
    if fondo:
        caja(x - 10, y - 8, ancho + 20, alto + 16, MARFIL, 4)
    lz.drawImage(str(LOGO), x, y, ancho, alto, mask="auto")


def arte(codigo, x, y, w, h):
    for carpeta in ("final", "borrador"):
        ruta = ID / "iconos" / carpeta / f"{codigo}.png"
        if ruta.exists():
            lz.drawImage(str(ruta), x, y, w, h, preserveAspectRatio=True, anchor="c", mask="auto")
            return
    lz.setStrokeColor(colors.grey)
    lz.setDash(3, 3)
    lz.circle(x + w / 2, y + h / 2, min(w, h) / 2 - 2, stroke=1, fill=0)
    lz.setDash()
    texto(x + w / 2, y + h / 2 - 3, "pendiente", 8, color=colors.grey, alin="c")


def cerrar(actual=None, claro=False):
    """Barra de navegación y número de página."""
    global pagina
    pagina += 1
    color = MARFIL if claro else CARBON
    lz.setStrokeColor(color)
    lz.setStrokeAlpha(.3)
    lz.line(0, 34, W, 34)
    lz.setStrokeAlpha(1)
    texto(24, 13, f"El Camino · {VERSION}", 8, "Inter-Bold", color)
    x = 150
    for i, nombre in enumerate(["Estrategia", "Voz", "Visual", "Brandbook", "Movimiento", "Digital", "Activos"]):
        activo = i == actual
        texto(x, 13, nombre, 8, "Inter-Bold" if activo else "Inter-Regular", NARANJA if activo and claro else color)
        if activo:
            caja(x, 8, stringWidth(nombre, "Inter-Bold", 8), 1.5, NARANJA)
        x += 74
    texto(W - 24, 13, f"{pagina:02d}", 9, "Inter-Bold", color, "r")
    lz.showPage()


def base(n, titulo, bajada=""):
    """Página de contenido con panel editorial contenido y eje cromático."""
    caja(0, 0, W, H, MARFIL)
    caja(0, 35, 252, H - 35, FONDOS[n])
    caja(252, 35, 3, H - 35, ARENA)
    texto(30, H - 46, f"{n + 1:02d}  /  {partes[n]['titulo'].upper()}"[:48], 8.5, "Inter-Bold", MARFIL)
    y = titular(30, H - 100, titulo, 198, 28, MARFIL)
    if bajada:
        parrafo(30, y - 12, 192, bajada, 10.5, MARFIL)
    lz.setStrokeColor(colors.Color(1, 1, 1, alpha=.22))
    lz.setLineWidth(.6)
    lz.line(30, 64, 222, 64)


def contenido(n, titulo, cuerpo):
    """Página editorial alternada: panel de capítulo o composición abierta."""
    pagina_siguiente = pagina + 1
    abierta = pagina_siguiente % 2 == 0
    flujo, filas = [], []
    if abierta:
        caja(0, 0, W, H, MARFIL)
        caja(48, H - 78, 34, 2, FONDOS[n])
        texto(48, H - 58, f"{n + 1:02d}  /  {partes[n]['titulo'].upper()}", 8.5, "Inter-Bold", GRIS)
        texto(W - 48, H - 58, f"{pagina_siguiente:02d}", 9, "Inter-Bold", FONDOS[n], "r")
        titular(48, H - 105, titulo, 820, 32, CARBON)
        lz.setStrokeColor(LINEA)
        lz.setLineWidth(.6)
        lz.line(48, H - 125, W - 48, H - 125)
        x_cuerpo, ancho_cuerpo, alto_cuerpo, y_tope = 48, 660, H - 160, H - 145
        lz.saveState()
        lz.setFillAlpha(.10)
        lz.setFillColor(FONDOS[n])
        lz.setFont("Manrope-Bold", 112)
        lz.drawRightString(W - 48, 118, f"{n + 1:02d}")
        lz.restoreState()
        lz.setStrokeColor(LINEA)
        lz.setLineWidth(.7)
        lz.line(758, 105, 758, 360)
        lz.setFillColor(FONDOS[n])
        lz.circle(758, 360, 4, stroke=0, fill=1)
        texto(778, 356, "EL CAMINO", 7.5, "Inter-Bold", GRIS)
    else:
        base(n, titulo)
        x_cuerpo, ancho_cuerpo, alto_cuerpo, y_tope = 282, 638, H - 110, H - 52

    for l in cuerpo.split("\n") + [""]:
        if l.startswith("|"):
            filas.append(l)
            continue
        if filas:
            datos = tablas("\n".join(filas))[0]
            largos = [max(12, min(42, max(len(f[i]) for f in datos))) for i in range(len(datos[0]))]
            minimo = [ancho_cuerpo * .105 for _ in largos]
            disponible = ancho_cuerpo - sum(minimo)
            anchos = [m + disponible * v / sum(largos) for m, v in zip(minimo, largos)]
            st = estilo("c", fontSize=10.2 if abierta else 10.5, leading=14.2 if abierta else 14.5,
                        spaceAfter=0, splitLongWords=0)
            cab = estilo("h", fontName="Inter-Bold", fontSize=9.5 if abierta else 10.5,
                         leading=13.5 if abierta else 14.5, textColor=MARFIL,
                         spaceAfter=0, splitLongWords=0)
            celdas = [[Paragraph(linea(c), cab if i == 0 else st) for c in f] for i, f in enumerate(datos)]
            t = Table(celdas, colWidths=anchos, repeatRows=1, hAlign="LEFT")
            reglas = [("BACKGROUND", (0, 0), (-1, 0), GRIS),
                      ("LINEBELOW", (0, 0), (-1, 0), 1.1, FONDOS[n]),
                      ("LINEBELOW", (0, 1), (-1, -1), .35, LINEA),
                      ("VALIGN", (0, 0), (-1, -1), "TOP"),
                      ("LEFTPADDING", (0, 0), (-1, -1), 8 if abierta else 7),
                      ("RIGHTPADDING", (0, 0), (-1, -1), 8 if abierta else 7),
                      ("TOPPADDING", (0, 0), (-1, -1), 7 if abierta else 8),
                      ("BOTTOMPADDING", (0, 0), (-1, -1), 7 if abierta else 8)]
            for ri in range(2, len(datos), 2):
                reglas.append(("BACKGROUND", (0, ri), (-1, ri), FILA))
            t.setStyle(TableStyle(reglas))
            flujo += [t, Spacer(1, 12 if abierta else 14)]
            filas = []
        l = l.strip()
        if l.startswith("- "):
            flujo.append(Paragraph(linea(l[2:]), estilo("l", fontSize=14 if abierta else 14,
                leading=21 if abierta else 20, leftIndent=16, spaceAfter=10), bulletText="•"))
        elif l and not l.startswith("|"):
            flujo.append(Paragraph(linea(l), estilo("p", fontSize=15 if abierta else 14,
                leading=22 if abierta else 21, spaceAfter=14 if abierta else 12)))

    marco = KeepInFrame(ancho_cuerpo, alto_cuerpo, flujo, mode="shrink")
    _, alto = marco.wrapOn(lz, ancho_cuerpo, alto_cuerpo)
    marco.drawOn(lz, x_cuerpo, y_tope - alto)
    cerrar(n)

# ---------- Páginas gráficas ----------
def g_logotipo(n):
    base(n, "Logotipo", "Boceto provisional hasta tener el vector. Mamaya Tech firma como respaldo.")
    ancho = lockup(350, 330, 90)
    lz.setStrokeColor(NARANJA)
    lz.setDash(4, 3)
    m = 90 * .45
    lz.rect(350 - m, 330 - m, ancho + 2 * m, 90 + 2 * m, stroke=1, fill=0)
    lz.setDash()
    texto(350, 240, "Área de protección: la altura de la «E» en los cuatro lados", 10)
    caja(322, 70, 300, 120, CARBON, 6)
    lockup(350, 108, 44, MARFIL)
    caja(642, 70, 290, 120, BLANCO, 6)
    logo_mamaya(687, 112, 200, fondo=False)
    cerrar(n)


def g_incorrectos(n):
    base(n, "Usos incorrectos", "Se usa siempre el archivo entregado, sin reconstruirlo.")
    casos = ["No deformar", "No rotar", "No cambiar el color", "No bajar la opacidad", "No añadir sombra", "No sobre fondos sin contraste"]
    for i, caso in enumerate(casos):
        x, y = 322 + (i % 3) * 205, 300 - (i // 3) * 210
        caja(x, y, 195, 180, ARENA if i == 5 else BLANCO, 4)
        lz.saveState()
        lz.translate(x + 30, y + 90)
        if i == 0:
            lz.scale(1.3, .6)
        if i == 1:
            lz.rotate(18)
        if i == 3:
            lz.setFillAlpha(.25)
        if i == 4:
            lockup(5, -5, 26, colors.grey)
        lockup(0, 0, 26, [CARBON, CARBON, colors.magenta, CARBON, CARBON, NARANJA][i])
        lz.restoreState()
        lz.setStrokeColor(colors.red)
        lz.setLineWidth(2)
        lz.line(x + 8, y + 8, x + 187, y + 172)
        lz.setLineWidth(1)
        texto(x + 8, y + 10, caso, 9, "Inter-Bold")
    cerrar(n)


def contraste(a, b):
    def luz(c):
        v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c.rgb()]
        return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
    alto, bajo = sorted((luz(a), luz(b)), reverse=True)
    return (alto + .05) / (bajo + .05)


def tinta(fondo):
    """Carbón o blanco, el que más contraste tenga sobre el fondo."""
    return max((CARBON, BLANCO), key=lambda t: contraste(fondo, t))


def g_color(n):
    filas = tablas(partes[n]["cuerpo"]["Color"])[0][1:]
    anchos = [150 if f[0] == "Marfil" else 135 for f in filas]
    x = 0
    for f, a in zip(filas, anchos):
        color = colors.HexColor(f[1])
        a = a * W / sum(anchos)
        caja(x, 35, a, H - 35, color)
        sobre = tinta(color)
        r, g, b = (round(v * 255) for v in color.rgb())
        parrafo(x + 10, 250, a - 16, f[0], 15, sobre, "Manrope-Bold")
        parrafo(x + 10, 200, a - 16, f[1], 11, sobre, "Inter-Bold")
        parrafo(x + 10, 180, a - 16, f"RGB {r}, {g}, {b}", 9, sobre)
        parrafo(x + 10, 150, a - 16, f[2], 9, sobre)
        ratio = contraste(color, MARFIL)
        uso = "texto sobre marfil" if ratio >= 4.5 else "no usar como texto sobre marfil"
        if f[0] != "Marfil":
            parrafo(x + 10, 95, a - 16, f"{ratio:.2f}:1, {uso}".replace(".", ","), 8, sobre)
        x += a
    texto(32, H - 60, "Color", 34, "Manrope-Bold", CARBON)
    caja(0, 0, W, 35, CARBON)
    cerrar(n, claro=True)


def g_tipografia(n):
    base(n, "Manrope e Inter", "Licencia OFL. Los archivos están en identidad/fuentes.")
    texto(325, 320, "Ag", 160, "Manrope-Bold", AZUL)
    texto(620, 320, "Ag", 160, "Inter-Regular", VERDE)
    for x, f in ((325, "Manrope-Bold"), (620, "Inter-Regular")):
        texto(x, 280, f.replace("-", " "), 12, "Inter-Bold")
        for i, t in enumerate(("ABCDEFGHIJKLMNÑOPQRSTUVWXYZ", "abcdefghijklmnñopqrstuvwxyz", "0123456789 ¿? ¡! áéíóú")):
            texto(x, 256 - i * 20, t, 13, f)
    texto(325, 150, "Este es el camino", 46, "Manrope-Bold")
    texto(325, 112, "El conocimiento que se comparte protege la operación.", 17)
    cerrar(n)


def g_iconos(n):
    caja(0, 0, W, H, MARFIL)
    texto(32, H - 52, "Iconografía", 28, "Manrope-Bold")
    piezas = iconos()
    for i, (codigo, nombre, _) in enumerate(piezas):
        x, y = 34 + (i % 8) * 113, 275 - (i // 8) * 215
        arte(codigo, x, y + 30, 100, 160 if i < 4 else 120)
        texto(x + 50, y + 14, nombre.split(":")[0], 9, "Inter-Bold", alin="c")
        texto(x + 50, y + 2, codigo, 8, color=GRIS, alin="c")
    texto(W - 32, H - 46, "Las piezas en borrador no son arte de producción.", 9, color=GRIS, alin="r")
    cerrar(n)


def g_composicion(n):
    base(n, "Composición", "Bloques rectos que disminuyen de arriba abajo: imagen, mensaje y firma.")
    for x, w, h, nombre in ((330, 190, 270, "Vertical"), (545, 190, 190, "Cuadrado"), (760, 170, 120, "Horizontal")):
        caja(x, 190, w, h * .62, AZUL)
        paisaje(x, 190 + h * .38, w, h * .62, ARENA)
        caja(x, 190 + h * .13, w, h * .25, CARBON)
        caja(x, 190, w, h * .13, MARFIL)
        lz.setStrokeColor(ARENA)
        lz.rect(x, 190, w, h, stroke=1, fill=0)
        texto(x + 8, 190 + h * .22, "Mensaje", 11, "Manrope-Bold", MARFIL)
        texto(x, 172, nombre, 10, "Inter-Bold")
    x = 330
    for color, parte, nombre in ((ARENA, 60, "Marfil 60 %"), (AZUL, 25, "Etapa 25 %"), (CARBON, 10, "Carbón 10 %"), (NARANJA, 5, "Naranja 5 %")):
        caja(x, 100, 6 * parte, 30, BLANCO if parte == 60 else color)
        texto(x, 84, nombre if parte > 5 else "5 %", 9)
        x += 6 * parte
    cerrar(n)


def g_aplicaciones(n):
    caja(0, 0, W, H, CARBON)
    texto(32, H - 52, "Aplicaciones", 28, "Manrope-Bold", MARFIL)
    for i, (etapa, color) in enumerate(ETAPAS):
        x = 40 + i * 130
        caja(x + 46, 390, 14, 45, color)
        caja(x, 210, 108, 180, MARFIL, 8)
        caja(x, 210, 108, 52, color, 8)
        arte(f"ICO-{i + 1:02d}", x + 14, 268, 80, 112)
        texto(x + 54, 232, etapa, 13, "Manrope-Bold", tinta(color), "c")
    texto(40, 188, "Portacredenciales por etapa", 10, color=MARFIL)
    caja(590, 210, 180, 180, AZUL)
    paisaje(590, 290, 180, 100, ARENA)
    texto(604, 258, "Este es el", 22, "Manrope-Bold", MARFIL)
    texto(604, 232, "camino", 22, "Manrope-Bold", MARFIL)
    texto(590, 188, "Anuncio 1:1", 10, color=MARFIL)
    for i, codigo in enumerate(("ICO-05", "ICO-11")):
        lz.setFillColor(MARFIL)
        lz.circle(850, 345 - i * 105, 48, stroke=0, fill=1)
        arte(codigo, 814, 309 - i * 105, 72, 72)
    texto(850, 176, "Adhesivo y pin", 10, color=MARFIL, alin="c")
    lz.setStrokeColor(ARENA)
    lz.setLineWidth(14)
    lz.circle(105, 100, 40, stroke=1, fill=0)
    lz.setLineWidth(1)
    caja(78, 122, 54, 38, ARENA, 8)
    texto(105, 134, "EC", 16, "Manrope-Bold", CARBON, "c")
    texto(170, 108, "Anillo de sello", 10, color=MARFIL)
    caja(330, 55, 250, 100, MARFIL, 4)
    lockup(350, 100, 30)
    logo_mamaya(350, 70, 90, fondo=False)
    texto(595, 108, "Tarjeta de reconocimiento", 10, color=MARFIL)
    cerrar(n, claro=True)


def g_tiempos(n):
    base(n, "Ritmo", "A mayor logro, más tiempo para celebrarlo.")
    filas = tablas(partes[n]["cuerpo"]["Duraciones y comportamiento"])[0][1:]
    mayor = max(int(f[1].split()[0]) for f in filas)
    for i, (accion, duracion, _) in enumerate(filas):
        y = 420 - i * 68
        ms = int(duracion.split()[0])
        texto(325, y + 26, accion, 12, "Inter-Bold")
        caja(325, y, 500 * ms / mayor, 16, ETAPAS[i % 4][1], 8)
        texto(335 + 500 * ms / mayor, y + 4, duracion, 11)
    cerrar(n)


def g_componentes(n):
    base(n, "Componentes", "Cada estado lleva texto e icono, no solo color.")
    for i, (estado, color) in enumerate((("Bloqueado", colors.grey), ("En curso", AZUL), ("En revisión", ARENA), ("Ganado", VERDE))):
        x = 322 + i * 154
        caja(x, 270, 140, 190, BLANCO, 12)
        lz.saveState()
        if i == 0:
            lz.setFillAlpha(.25)
        arte("ICO-05", x + 30, 350, 80, 95)
        lz.restoreState()
        texto(x + 70, 325, "Lectura", 14, "Manrope-Bold", alin="c")
        caja(x + 16, 286, 108, 22, color, 11)
        texto(x + 70, 293, estado, 9, "Inter-Bold", CARBON if i == 2 else BLANCO, "c")
    texto(322, 225, "Barra del camino: 4 de 10 logros", 12, "Inter-Bold")
    for i in range(10):
        caja(322 + i * 61, 192, 54, 16, VERDE if i < 4 else BLANCO, 8)
    for i, (t, color, tinta) in enumerate((("Enviar evidencia", AZUL, BLANCO), ("Guardar borrador", BLANCO, CARBON))):
        caja(322 + i * 190, 100, 170, 44, color, 12)
        texto(407 + i * 190, 117, t, 12, "Inter-Bold", tinta, "c")
    cerrar(n)


GRAFICAS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("g_")}


def leer_partes():
    for ruta in sorted((RAIZ / "marca").glob("*.md")):
        lineas = ruta.read_text(encoding="utf-8").split("\n")
        titulo, bajada, resto = lineas[0].lstrip("# "), lineas[1], "\n".join(lineas[2:])
        bloques, cuerpo = [], {}
        for trozo in re.split(r"(?m)^(?=## |<!-- pagina:)", resto):
            if m := re.match(r"<!-- pagina: (\w+) -->(.*)", trozo, re.S):
                if m[1] not in GRAFICAS:
                    raise SystemExit(f"{ruta.name}: página gráfica desconocida '{m[1]}'")
                bloques.append(("grafica", m[1]))
            elif trozo.startswith("## "):
                nombre, _, texto_md = trozo[3:].partition("\n")
                cuerpo[nombre] = texto_md.strip()
                bloques.append(("texto", nombre))
        partes.append(dict(titulo=titulo, bajada=bajada, bloques=bloques, cuerpo=cuerpo))
    if len(partes) != 7:
        raise SystemExit(f"Se esperaban 7 partes en marca/ y hay {len(partes)}")


def generar_marca():
    global lz, pagina
    partes.clear()
    pagina = 0
    leer_partes()
    SALIDA.mkdir(exist_ok=True)
    lz = Canvas(str(SALIDA / "sistema-de-marca.pdf"), pagesize=(W, H))
    lz.setTitle("El Camino: Sistema de marca")
    lz.setAuthor("Mamaya Tech")

    # Portada: contraste tipográfico, paisaje a sangre y firma secundaria.
    paisaje(468, 35, 492, H - 35, ARENA)
    caja(0, 0, 492, H, CARBON)
    caja(44, 442, 34, 3, NARANJA)
    texto(44, 408, "PROGRAMA DE DESARROLLO  /  MAMAYA TECH", 8.5, "Inter-Bold", MARFIL)
    texto(42, 302, "El Camino", 68, "Manrope-Bold", MARFIL)
    texto(44, 260, "Sistema de marca", 25, "Manrope-Bold", NARANJA)
    lz.setStrokeColor(colors.Color(1, 1, 1, alpha=.25))
    lz.line(44, 232, 420, 232)
    texto(44, 205, f"VERSIÓN {VERSION}  ·  PROPUESTA PARA APROBACIÓN", 8.5, "Inter-Bold", MARFIL)
    texto(44, 94, "Nadie empieza solo.", 17, "Manrope-Bold", MARFIL)
    logo_mamaya(44, 48, 128)
    caja(0, 0, W, 35, CARBON)
    cerrar(claro=True)

    caja(0, 0, W, H, CARBON)
    caja(44, H - 60, 34, 3, NARANJA)
    texto(44, H - 96, "Contenido", 31, "Manrope-Bold", MARFIL)
    texto(W - 44, H - 92, "EL CAMINO  /  SISTEMA DE MARCA", 8, "Inter-Bold", ARENA, "r")
    for i, p in enumerate(partes):
        y = 388 - i * 47
        lz.setStrokeColor(colors.Color(1, 1, 1, alpha=.16))
        lz.setLineWidth(.5)
        lz.line(44, y - 13, W - 44, y - 13)
        texto(44, y, f"{i + 1:02d}", 18, "Manrope-Bold", ARENA)
        texto(105, y, p["titulo"], 22, "Manrope-Bold", MARFIL)
        texto(W - 44, y + 2, "CAPÍTULO", 7, "Inter-Bold", ARENA, "r")
    cerrar(claro=True)

    for n, p in enumerate(partes):
        paisaje(0, 0, 560, H, ARENA if FONDOS[n] != ARENA else AZUL)
        caja(560, 0, 400, H, FONDOS[n])
        texto(600, 430, f"{n + 1:02d}", 80, "Manrope-Bold", MARFIL)
        y = titular(600, 340, p["titulo"], 320, 38, MARFIL)
        parrafo(600, y - 4, 310, p["bajada"], 14, MARFIL)
        caja(0, 0, W, 35, CARBON)
        cerrar(n, claro=True)
        for tipo, nombre in p["bloques"]:
            if tipo == "grafica":
                GRAFICAS[nombre](n)
            else:
                contenido(n, nombre, p["cuerpo"][nombre])

    paisaje(0, 0, W, H, ARENA)
    texto(44, 450, "Este es", 72, "Manrope-Bold", CARBON)
    texto(44, 375, "el camino.", 72, "Manrope-Bold", CARBON)
    caja(0, 0, W, 35, CARBON)
    cerrar(claro=True)
    lz.save()
    print(f"Generado salida/sistema-de-marca.pdf ({pagina} páginas)")


if __name__ == "__main__":
    generar_marca()
