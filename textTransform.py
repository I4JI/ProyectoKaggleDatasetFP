import re

def transformText(text, L, PAD_CHAR):
    # 1) Mayúsculas
    t = text.upper()

    # 2) Trim
    t = t.strip()

    # 3) Colapsar espacios internos
    t = re.sub(r"\s+", " ", t)

    # 4) Ajustar longitud fija
    if len(t) > L:
        t = t[:L]
    elif len(t) < L:
        t = t + PAD_CHAR * (L - len(t))

    return t
