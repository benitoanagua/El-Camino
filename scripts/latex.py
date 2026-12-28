"""Compatibilidad histórica: ya no se invoca XeLaTeX ni se requiere TeX Live."""
from maestro import RAIZ
SALIDA=RAIZ/"salida"
TEX=SALIDA/"tex"
def compilar(*args,**kwargs):
 raise RuntimeError("La compilación LaTeX fue retirada. Ejecuta scripts/pdf.py con ReportLab.")
