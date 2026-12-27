"""Convierte Markdown del repositorio a LaTeX y compila los PDF editoriales con XeLaTeX."""
import re
import shutil
import subprocess

from maestro import RAIZ, VERSION, colores

SALIDA = RAIZ / "salida"
TEX = SALIDA / "tex"
ESPECIALES = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
              "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
CLAVES = {"Arena": "arena", "Azul": "azul", "Verde": "verde", "Carbón": "carbon",
          "Marfil": "marfil", "Naranja Mamaya": "naranja", "Gris Mamaya": "gris"}


def preparar():
    TEX.mkdir(parents=True, exist_ok=True)
    lineas = [rf"\definecolor{{{CLAVES[n]}}}{{HTML}}{{{v.lstrip('#')}}}" for n, v in colores().items()]
    lineas += [r"\definecolor{linea}{HTML}{D8CCB9}",
               rf"\newcommand\fuentes{{{(RAIZ / 'identidad' / 'fuentes').as_posix()}/}}",
               rf"\newcommand\version{{{VERSION}}}"]
    (TEX / "colores.tex").write_text("\n".join(lineas), encoding="utf-8")
    (TEX / "elcamino.sty").write_text((RAIZ / "latex" / "elcamino.sty").read_text(encoding="utf-8"), encoding="utf-8")


def en_linea(texto):
    texto = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", texto).replace("`", "")
    texto = "".join(ESPECIALES.get(c, c) for c in texto)
    texto = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", texto)
    return re.sub(r"\*(.+?)\*", r"\\textit{\1}", texto)


def tablas(texto):
    """Devuelve cada tabla Markdown como lista de filas."""
    grupos, actual = [], []
    for linea in texto.split("\n") + [""]:
        if linea.startswith("|"):
            celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in celdas):
                actual.append(celdas)
        elif actual:
            grupos.append(actual)
            actual = []
    return grupos


def tabla(filas, larga=True):
    pesos = [max(9, min(36, max(len(f[i]) for f in filas))) for i in range(len(filas[0]))]
    columnas = "".join(rf">{{\raggedright\arraybackslash\hsize={p * len(pesos) / sum(pesos):.3f}\hsize}}X" for p in pesos)
    cabeza = " & ".join(rf"\color{{marfil}}\bfseries {en_linea(c)}" for c in filas[0])
    cuerpo = "".join(" & ".join(map(en_linea, f)) + r" \\ \hline" + "\n" for f in filas[1:])
    entorno = "xltabular" if larga else "tabularx"
    repetir = r"\endhead " if larga else ""
    tamano = r"\footnotesize" if larga else ""
    return (rf"{{{tamano}\begin{{{entorno}}}{{\linewidth}}{{{columnas}}}" "\n"
            rf"\rowcolor{{carbon}} {cabeza} \\ {repetir}" "\n" f"{cuerpo}" rf"\end{{{entorno}}}}}")


def a_latex(texto, larga=True):
    salida, filas, lista = [], [], None

    def cerrar_lista():
        nonlocal lista
        if lista:
            salida.append(rf"\end{{{lista}}}")
            lista = None

    for linea in re.sub(r"<!--.*?-->", "", texto, flags=re.S).split("\n") + [""]:
        if linea.startswith("|"):
            cerrar_lista()
            filas.append(linea)
            continue
        if filas:
            salida.append(tabla(tablas("\n".join(filas))[0], larga))
            filas = []
        linea = linea.strip()
        item = re.match(r"(?:-( \[ \])?|\d+\.) (.+)", linea)
        if item:
            tipo = "itemize" if linea.startswith("-") else "enumerate"
            if lista != tipo:
                cerrar_lista()
                salida.append(rf"\begin{{{tipo}}}")
                lista = tipo
            salida.append(rf"\item {en_linea(item[2])}")
            continue
        cerrar_lista()
        titulo = re.match(r"(#{1,3}) (.+)", linea)
        if titulo:
            nivel = len(titulo[1])
            tam, color = {1: (30, "carbon"), 2: (19, "azul"), 3: (14, "gris")}[nivel]
            previo = r"\clearpage" if nivel == 1 else r"\par\vspace{8pt}"
            salida.append(rf"{previo}\titular{{{color}}}{{{tam}pt}}{{{en_linea(titulo[2])}}}\nopagebreak")
        elif linea and linea != "---":
            salida.append(en_linea(linea.removeprefix("> ")) + r"\par")
    return "\n".join(salida)


def compilar(nombre, documento):
    ejecutable = shutil.which("xelatex")
    if not ejecutable:
        raise SystemExit(
            "No se encontró XeLaTeX (xelatex). En Arch Linux instálalo con: "
            "sudo pacman -S texlive-xetex texlive-latexextra texlive-pictures texlive-langspanish"
        )
    preparar()
    (TEX / f"{nombre}.tex").write_text(documento, encoding="utf-8")
    orden = [ejecutable, "-interaction=nonstopmode", "-halt-on-error", f"{nombre}.tex"]
    for _ in range(2):
        hecho = subprocess.run(orden, cwd=TEX, capture_output=True, text=True, errors="replace")
        if hecho.returncode:
            raise SystemExit(f"XeLaTeX falló en {nombre}:\n{hecho.stdout[-3000:]}\n{hecho.stderr[-1000:]}")
    (TEX / f"{nombre}.pdf").replace(SALIDA / f"{nombre}.pdf")
    print(f"Generado salida/{nombre}.pdf")
