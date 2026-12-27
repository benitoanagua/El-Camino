"""Sistema de marca (16:9) desde marca/*.md, dibujado con TikZ. Lo llama pdf.py.

En marca/*.md: "# Título" abre una parte, la línea siguiente es su bajada, cada "## " es una
página y "<!-- pagina: nombre -->" inserta una página gráfica (funciones g_*)."""
import re

from latex import a_latex, compilar, en_linea, tablas
from maestro import RAIZ, colores

ID = RAIZ / "identidad"
LOGO = (ID / "logo" / "mamaya-tech.png").as_posix()
W, H = 960, 540
NOMBRES = ["Estrategia", "Voz", "Visual", "Brandbook", "Movimiento", "Digital", "Activos"]
# fondo y tinta de cada capítulo
CAPITULOS = [("verde", "marfil"), ("azul", "marfil"), ("arena", "carbon"), ("carbon", "marfil"),
             ("azul", "marfil"), ("verde", "marfil"), ("gris", "marfil")]
ETAPAS = [("Iniciado", "arena", "carbon"), ("Aprendiz", "azul", "marfil"),
          ("Guardián", "verde", "marfil"), ("Maestro", "carbon", "marfil")]

paginas, partes, d = [], [], []


def caja(x, y, w, h, color, extra=""):
    d.append(rf"\fill[{color}{extra}] ({x},{y}) rectangle ++({w},{h});")


def texto(x, y, t, tam=11, color="carbon", ancla="base west", cond=False, ancho=None, extra=""):
    fuente = rf"\condensada " if cond else ""
    ajuste = r"\spaceskip=.3em " if cond else ""
    caja_ancho = f",text width={ancho}bp,align=left" if ancho else ""
    d.append(rf"\node[{color},anchor={ancla},inner sep=0pt{caja_ancho}{extra}] at ({x},{y}) "
             rf"{{{fuente}\fontsize{{{tam}bp}}{{{tam * 1.3:.1f}bp}}\selectfont{ajuste} {t}}};")


def titulo(x, y, t, tam, color, ancho=600):
    texto(x, y, rf"\hyphenpenalty=10000 \raggedright\MakeUppercase{{{en_linea(t)}}}", tam, color,
          "north west", True, ancho)


def imagen(ruta, x, y, ancho, alto=None):
    limite = f",height={alto}bp,keepaspectratio" if alto else ""
    d.append(rf"\node[anchor=south west,inner sep=0pt] at ({x},{y}) {{\includegraphics[width={ancho}bp{limite}]{{{ruta}}}}};")


def paisaje(x, y, w, h, cielo="arena"):
    """Símbolo en grande: cielo, sol, montañas y camino (boceto vectorial)."""
    def p(a, b):
        return f"({x + w * a:.1f},{y + h * b:.1f})"
    d.append(rf"\begin{{scope}}\clip ({x},{y}) rectangle ++({w},{h});")
    caja(x, y, w, h, cielo)
    d.append(rf"\fill[naranja] {p(.62, .58)} circle ({w * .17:.1f});")
    for color, puntos in (("gris", [(0, .38), (.28, .66), (.5, .4), (.76, .6), (1, .36)]),
                          ("carbon", [(0, .24), (.22, .36), (.55, .5), (.8, .3), (1, .4)])):
        d.append(rf"\fill[{color}] {p(0, 0)} -- " + " -- ".join(p(*q) for q in puntos) + f" -- {p(1, 0)} -- cycle;")
    d.append(rf"\fill[marfil] {p(.2, 0)} .. controls {p(.75, .16)} and {p(.3, .24)} .. {p(.55, .48)}"
             rf" .. controls {p(.4, .24)} and {p(.95, .18)} .. {p(.55, 0)} -- cycle;")
    d.append(r"\end{scope}")


def lockup(x, y, alto, color="carbon"):
    paisaje(x, y, alto, alto)
    texto(x + alto * 1.25, y + alto * .22, "EL CAMINO", alto * .8, color, cond=True)


def cerrar(fondo="marfil", tinta="carbon"):
    n = len(paginas) + 1
    actual = d.pop(0) if d and d[0].startswith("%") else "%"
    paginas.append("\n".join([
        rf"\pagecolor{{{fondo}}}\begin{{tikzpicture}}[remember picture,overlay,shift={{(current page.south west)}},x=1bp,y=1bp]",
        *d, r"\end{tikzpicture}", rf"\riel{{{tinta}}}{{El Camino · Sistema de marca {actual[1:]}}}{{{n:02d}}}\null\newpage"]))
    d.clear()


def arte(codigo, x, y, w, h):
    for carpeta in ("final", "borrador"):
        ruta = ID / "iconos" / carpeta / f"{codigo}.png"
        if ruta.exists():
            imagen(ruta.as_posix(), x, y, w, h)
            return
    d.append(rf"\draw[gris,dashed] ({x + w / 2},{y + h / 2}) circle ({min(w, h) / 2 - 2});")
    texto(x + w / 2, y + h / 2, "pendiente", 8, "gris", "center")


def cabecera(n, nombre, bajada=""):
    """Título grande a la izquierda con barra de acento."""
    d.insert(0, f"%· {NOMBRES[n]}")
    color = CAPITULOS[n][0]
    caja(60, H - 10, 180, 10, color)
    titulo(60, H - 48, nombre, 44, "carbon", 220)
    if bajada:
        texto(60, 130, en_linea(bajada), 11, "carbon", "north west", ancho=200)


def contenido(n, nombre, cuerpo):
    d.insert(0, f"%· {NOMBRES[n]}")
    caja(60, H - 10, 180, 10, CAPITULOS[n][0])
    titulo(60, H - 48, nombre, 44, "carbon", 840)
    interior = a_latex(cuerpo, larga=False)
    texto(60, H - 135, rf"\adjustbox{{max totalheight=370bp}}{{\begin{{minipage}}{{840bp}}\setlength\parskip{{9bp}}{interior}\end{{minipage}}}}",
          14, "carbon", "north west")
    cerrar()


def g_logotipo(n):
    cabecera(n, "Logotipo", "Boceto provisional hasta tener el vector. Mamaya Tech firma como respaldo.")
    lockup(350, 340, 90)
    d.append(r"\draw[naranja,dashed] (310,300) rectangle (750,470);")
    texto(310, 270, "Área de protección: la altura de la «E» en los cuatro lados")
    caja(310, 70, 300, 140, "carbon")
    lockup(345, 118, 44, "marfil")
    caja(630, 70, 290, 140, "white")
    imagen(LOGO, 675, 122, 200)
    cerrar()


def g_incorrectos(n):
    cabecera(n, "Usos incorrectos", "Se usa siempre el archivo entregado, sin reconstruirlo.")
    casos = [("No deformar", "xscale=1.3,yscale=.6", "carbon"), ("No rotar", "rotate=18", "carbon"),
             ("No cambiar el color", "", "magenta"), ("No bajar la opacidad", "opacity=.25", "carbon"),
             ("No añadir sombra", "", "carbon"), ("No sobre fondos sin contraste", "", "naranja")]
    for i, (caso, efecto, color) in enumerate(casos):
        x, y = 310 + (i % 3) * 210, 280 - (i // 3) * 220
        caja(x, y, 195, 195, "arena" if i == 5 else "white")
        if i == 4:
            texto(x + 33, y + 92, "EL CAMINO", 30, "gray", cond=True)
        texto(x + 97, y + 100, "EL CAMINO", 30, color, "center", True, extra=",transform shape," + efecto if efecto else "")
        d.append(rf"\draw[red,line width=2bp] ({x + 10},{y + 10}) -- ({x + 185},{y + 185});")
        texto(x + 10, y + 12, rf"\bfseries {caso}", 9)
    cerrar()


def contraste(a, b):
    def luz(hexa):
        v = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
        return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
    alto, bajo = sorted((luz(a), luz(b)), reverse=True)
    return (alto + .05) / (bajo + .05)


def g_color(n):
    d.insert(0, f"%· {NOMBRES[n]}")
    paleta = colores()
    filas = tablas(partes[n]["cuerpo"]["Color"])[0][1:]
    claves = ["arena", "azul", "verde", "carbon", "marfil", "naranja", "gris"]
    ancho = (W - 40) / len(filas)
    for i, (f, clave) in enumerate(zip(filas, claves)):
        x = 40 + i * ancho
        caja(x, 0, ancho + .5, H, clave)
        tinta = "carbon" if contraste(f[1], paleta["Carbón"]) > contraste(f[1], "#FFFFFF") else "white"
        titulo(x + 10, 260, f[0], 24, tinta, ancho - 16)
        ratio = contraste(f[1], paleta["Marfil"])
        nota = "" if clave == "marfil" else (f"{ratio:.2f}:1 ".replace(".", ",") +
                                             ("texto sobre marfil" if ratio >= 4.5 else "no usar como texto sobre marfil"))
        rgb = ", ".join(str(int(f[1][j:j + 2], 16)) for j in (1, 3, 5))
        texto(x + 10, 190, rf"\raggedright {en_linea(f[1])}\\RGB {rgb}\\[6bp]{en_linea(f[2])}\\[6bp]{nota}",
              9, tinta, "north west", ancho=ancho - 18)
    titulo(60, H - 30, "Color", 60, "carbon")
    cerrar(tinta="carbon")


def g_tipografia(n):
    cabecera(n, "Barlow e Inter", "Licencia OFL. Los archivos están en identidad/fuentes.")
    texto(330, 320, "Ag", 170, "azul", cond=True)
    texto(630, 320, "Ag", 170, "verde")
    for x, nombre, cond in ((330, "Barlow Condensed ExtraBold", True), (630, "Inter Regular", False)):
        texto(x, 285, rf"\bfseries {nombre}", 12)
        for i, t in enumerate(("ABCDEFGHIJKLMNÑOPQRSTUVWXYZ", "abcdefghijklmnñopqrstuvwxyz", "0123456789 ¿? ¡! áéíóú")):
            texto(x, 258 - i * 22, t, 12, cond=cond)
    texto(330, 130, "ESTE ES EL CAMINO", 72, cond=True)
    texto(330, 100, "El conocimiento que se comparte protege la operación.", 17)
    cerrar()


def g_iconos(n):
    d.insert(0, f"%· {NOMBRES[n]}")
    titulo(60, H - 28, "Iconografía", 44, "carbon")
    filas = [f for t in tablas((ID / "iconografia.md").read_text(encoding="utf-8")) for f in t[1:] if f[0].startswith("ICO-")]
    if len(filas) != 16:
        raise SystemExit(f"Se esperaban 16 piezas en iconografia.md y hay {len(filas)}")
    for i, f in enumerate(filas):
        x, y = 55 + (i % 8) * 110, 270 - (i // 8) * 215
        arte(f[0], x, y + 35, 98, 140)
        texto(x + 49, y + 18, rf"\bfseries {en_linea(f[1].split(':')[0])}", 9, ancla="base")
        texto(x + 49, y + 4, f[0], 8, "gris", "base")
    texto(W - 40, H - 40, "Las piezas en borrador no son arte de producción.", 9, "gris", "base east")
    cerrar()


def g_composicion(n):
    cabecera(n, "Composición", "Bloques rectos: título, imagen y firma, con un solo acento.")
    for x, w, h, nombre in ((310, 180, 270, "Vertical"), (515, 190, 190, "Cuadrado"), (730, 190, 120, "Horizontal")):
        caja(x, 190, w, h, "carbon")
        paisaje(x, 190, w, h * .55)
        caja(x + 12, 190 + h - 6, w * .4, 6, "arena")
        texto(x + 12, 190 + h - 36, "MENSAJE", 24, "marfil", cond=True)
        texto(x, 172, rf"\bfseries {nombre}", 10)
    x = 310
    for color, parte, nombre in (("white", 60, "Marfil 60 \\%"), ("azul", 25, "Etapa 25 \\%"),
                                 ("carbon", 10, "Carbón 10 \\%"), ("naranja", 5, "5 \\%")):
        caja(x, 100, 6 * parte, 30, color)
        texto(x, 82, nombre, 9)
        x += 6 * parte
    cerrar()


def g_aplicaciones(n):
    d.insert(0, f"%· {NOMBRES[n]}")
    titulo(60, H - 28, "Aplicaciones", 44, "marfil")
    for i, (etapa, color, tinta) in enumerate(ETAPAS):
        x = 60 + i * 128
        caja(x + 47, 390, 14, 45, color)
        caja(x, 210, 108, 180, "marfil")
        caja(x, 210, 108, 52, color)
        arte(f"ICO-{i + 1:02d}", x + 14, 268, 80, 112)
        texto(x + 54, 236, etapa.upper(), 18, tinta, "base", True)
    texto(60, 188, "Portacredenciales por etapa", 10, "marfil")
    caja(590, 210, 180, 180, "azul")
    paisaje(590, 210, 180, 80)
    titulo(604, 376, "Este es el camino", 34, "marfil", 160)
    texto(590, 188, "Anuncio 1:1", 10, "marfil")
    for i, codigo in enumerate(("ICO-05", "ICO-11")):
        d.append(rf"\fill[marfil] (860,{345 - i * 105}) circle (48);")
        arte(codigo, 824, 309 - i * 105, 72, 72)
    texto(860, 180, "Adhesivo y pin", 10, "marfil", "base")
    d.append(r"\draw[arena,line width=14bp] (120,100) circle (40);")
    texto(120, 140, "EC", 26, "carbon", "center", True, extra=",fill=arena,inner sep=6bp")
    texto(185, 108, "Anillo de sello", 10, "marfil")
    caja(330, 55, 250, 100, "marfil")
    lockup(350, 110, 30)
    imagen(LOGO, 350, 72, 90)
    texto(595, 108, "Tarjeta de reconocimiento", 10, "marfil")
    cerrar("carbon", "marfil")


def g_tiempos(n):
    cabecera(n, "Ritmo", "A mayor logro, más tiempo para celebrarlo.")
    filas = tablas(partes[n]["cuerpo"]["Duraciones y comportamiento"])[0][1:]
    mayor = max(int(f[1].split()[0]) for f in filas)
    for i, (accion, duracion, _) in enumerate(filas):
        y = 400 - i * 70
        largo = 500 * int(duracion.split()[0]) / mayor
        texto(310, y + 26, rf"\bfseries {en_linea(accion)}", 12)
        caja(310, y, largo, 18, ETAPAS[i % 4][1])
        texto(320 + largo, y + 4, en_linea(duracion), 11)
    cerrar()


def g_componentes(n):
    cabecera(n, "Componentes", "Cada estado lleva texto e icono, no solo color.")
    for i, (estado, color, tinta) in enumerate((("Bloqueado", "gris", "marfil"), ("En curso", "azul", "marfil"),
                                                ("En revisión", "arena", "carbon"), ("Ganado", "verde", "marfil"))):
        x = 310 + i * 154
        caja(x, 270, 140, 190, "white")
        arte("ICO-05", x + 30, 350, 80, 95)
        if i == 0:
            caja(x + 30, 350, 80, 95, "white", ",opacity=.75")
        texto(x + 70, 325, "LECTURA", 20, "carbon", "base", True)
        caja(x + 16, 286, 108, 22, color)
        texto(x + 70, 293, rf"\bfseries {estado}", 9, tinta, "base")
    texto(310, 225, r"\bfseries Barra del camino: 4 de 10 logros", 12)
    for i in range(10):
        caja(310 + i * 61, 192, 55, 16, "verde" if i < 4 else "white")
    for i, (t, color, tinta) in enumerate((("Enviar evidencia", "azul", "marfil"), ("Guardar borrador", "white", "carbon"))):
        caja(310 + i * 190, 100, 170, 44, color)
        texto(395 + i * 190, 117, rf"\bfseries {t}", 12, tinta, "base")
    cerrar()


def leer_partes():
    partes.clear()
    for ruta in sorted((RAIZ / "marca").glob("*.md")):
        lineas = ruta.read_text(encoding="utf-8").split("\n")
        bloques, cuerpo = [], {}
        for trozo in re.split(r"(?m)^(?=## |<!-- pagina:)", "\n".join(lineas[2:])):
            if m := re.match(r"<!-- pagina: (\w+) -->", trozo):
                if f"g_{m[1]}" not in globals():
                    raise SystemExit(f"{ruta.name}: página gráfica desconocida '{m[1]}'")
                bloques.append(("grafica", m[1]))
            elif trozo.startswith("## "):
                nombre, _, md = trozo[3:].partition("\n")
                cuerpo[nombre] = md.strip()
                bloques.append(("texto", nombre))
        partes.append(dict(titulo=lineas[0].lstrip("# "), bajada=lineas[1], bloques=bloques, cuerpo=cuerpo))
    if len(partes) != 7:
        raise SystemExit(f"Se esperaban 7 partes en marca/ y hay {len(partes)}")


def generar_marca():
    paginas.clear()
    leer_partes()

    caja(60, H - 12, 260, 12, "arena")
    paisaje(560, 0, 400, H)
    titulo(60, 380, "El Camino", 120, "marfil")
    titulo(60, 265, "Sistema de marca", 54, "arena")
    texto(60, 100, "Nadie empieza solo.", 17, "marfil")
    caja(52, 40, 144, 32, "marfil")
    imagen(LOGO, 60, 47, 128)
    cerrar("carbon", "marfil")

    titulo(60, H - 40, "Contenido", 72, "marfil")
    for i, p in enumerate(partes):
        x, y = 60 + (i // 4) * 440, 340 - (i % 4) * 66
        texto(x, y, f"{i + 1:02d}", 24, "arena", cond=True)
        texto(x + 55, y, en_linea(p["titulo"]), 15, "marfil")
        d.append(rf"\draw[marfil,line width=.5bp] ({x},{y - 16}) -- ++(390,0);")
    cerrar("azul", "marfil")

    for n, p in enumerate(partes):
        fondo, tinta = CAPITULOS[n]
        acento = "carbon" if fondo == "arena" else "arena"
        caja(60, H - 12, 260, 12, acento)
        caja(60, 0, 260, 12, acento)
        titulo(60, 450, f"{n + 1:02d}", 72, acento)
        titulo(60, 340, p["titulo"], 82, tinta, 640)
        texto(60, 80, en_linea(p["bajada"]), 16, tinta, ancho=420)
        cerrar(fondo, tinta)
        for tipo, nombre in p["bloques"]:
            if tipo == "grafica":
                globals()[f"g_{nombre}"](n)
            else:
                contenido(n, nombre, p["cuerpo"][nombre])

    caja(60, H - 12, 260, 12, "arena")
    titulo(60, 360, "Este es el camino", 120, "marfil", 600)
    caja(52, 50, 144, 36, "marfil")
    imagen(LOGO, 60, 58, 128)
    cerrar("azul", "marfil")

    compilar("sistema-de-marca", "\n".join([
        r"\documentclass{article}", rf"\usepackage[paperwidth={W}bp,paperheight={H}bp,margin=0pt]{{geometry}}",
        r"\usepackage{elcamino}", r"\pagestyle{empty}", r"\begin{document}", *paginas, r"\end{document}"]))
