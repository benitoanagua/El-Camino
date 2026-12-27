"""Estilo común de Word, PowerPoint y Excel. Usa Arial Narrow, presente en Office, en lugar de la condensada."""
from maestro import colores

TITULO, TEXTO = "Arial Narrow", "Arial"
PALETA = {k: v.lstrip("#") for k, v in colores().items()}
