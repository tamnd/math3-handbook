"""F5, Chapter 13, fig:mrdp-opening. The plan of the proof of the MRDP theorem.

Five boxes: the Pell sequences of Section 13.3 lead to m = n^k (Matiyasevich), the packing of a bounded universal
quantifier (Davis, Putnam, Robinson) joins it, and both lead to the theorem that the c.e. sets are Diophantine.
A dashed arrow from register machines (Jones and Matiyasevich) gives the second route. The years are those of
EVENTS in f5mrdp, checked there against the keys of the papers.
"""
from f5mrdp import year

from mhb.figlib import FULL, figure, tint

Y_EXP, Y_DPR, Y_REG = year("matiyasevich1970"), year("davisputnamrobinson1961"), year("jonesmatiyasevich1984")
assert (Y_DPR, Y_EXP, Y_REG) == (1961, 1970, 1984)

BOXES = {
    "pell": ((0.0, 1.3), r"\text{Pell sequences}", r"x_n(a), \ y_n(a)"),
    "exp": ((4.0, 1.3), r"m = n^k \text{ is Diophantine}", rf"\text{{Matiyasevich {Y_EXP}}}"),
    "bounded": ((4.0, 0.0), r"\text{bounded } \forall \text{ in one number}",
                rf"\text{{Davis, Putnam, Robinson {Y_DPR}}}"),
    "reg": ((4.0, -1.3), r"\text{register machines}", rf"\text{{Jones, Matiyasevich {Y_REG}}}"),
    "mrdp": ((8.3, 0.0), r"\text{c.e.} = \text{Diophantine}", r"\text{MRDP theorem}"),
}
BW, BH = 3.3, 0.9

ALT = ("Five rounded boxes joined by arrows. Pell sequences x_n(a), y_n(a) lead to m = n^k is Diophantine, "
       "Matiyasevich 1970. That box and the box bounded for all in one number, Davis, Putnam, "
       "Robinson 1961, both lead to c.e. = Diophantine, the MRDP theorem. A dashed arrow from register machines, "
       "Jones and Matiyasevich 1984, leads to the same box.")


def mid(name, side):
    (x, y), _, _ = BOXES[name]
    return {"left": (x, y + BH / 2), "right": (x + BW, y + BH / 2)}[side]


@figure("f5-mrdp-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    for name, ((x, y), top, bottom) in BOXES.items():
        fill = tint("accent", 0.7) if name == "mrdp" else tint("accent", 0.9)
        c.rounded_rect(x, y, x + BW, y + BH, 0.15, color="ink", width=0.5, fill=fill)
        c.label((x + BW / 2, y + 0.62), top, pos="center", size="footnotesize")
        c.label((x + BW / 2, y + 0.27), bottom, pos="center", size="scriptsize", color="muted")
    c.arrow(mid("pell", "right"), mid("exp", "left"), width=0.6)
    for name in ("exp", "bounded"):
        c.arrow(mid(name, "right"), mid("mrdp", "left"), width=0.6)
    c.arrow(mid("reg", "right"), mid("mrdp", "left"), width=0.6, dash="dashed")
