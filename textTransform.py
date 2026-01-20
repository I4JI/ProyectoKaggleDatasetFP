import re

def transformText(text, L, PAD_CHAR):
    t = text.upper()
    t = t.strip()
    t = re.sub(r"\s+", " ", t)

    if len(t) > L:
        t = t[:L]
    elif len(t) < L:
        t = t + PAD_CHAR * (L - len(t))

    return t
