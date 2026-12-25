"""F9, Chapter 7, fig:pcar-product. The four models of a product."""

from mhb.figlib import FULL, figure

AT = {"M": (0, 0), "M[G]": (-1.9, 1.3), "M[H]": (1.9, 1.3), "M[G][H] = M[H][G]": (0, 2.6)}
ARROWS = [("M", "M[G]", "G", "below left"), ("M", "M[H]", "H", "below right"),
          ("M[G]", "M[G][H] = M[H][G]", "H", "above left"), ("M[H]", "M[G][H] = M[H][G]", "G", "above right")]
assert all(AT[q][1] > AT[p][1] for p, q, _, _ in ARROWS)

ALT = ("A diamond of four models: M at the bottom, M[G] on the left, M[H] on the right, and M[G][H] = M[H][G] at the "
       "top. The arrow from M to M[G] has the label G, and the one from M[G] to the top has the label H. The arrow "
       "from M to M[H] has the label H, and the one from M[H] to the top has the label G.")


@figure("f9-pcar-product", size=(FULL * 0.7, 1.9), alt=ALT)
def product(c):
    for s, p in AT.items():
        c.label(p, s, pos="center", size="small")
    for p, q, s, pos in ARROWS:
        (x0, y0), (x1, y1) = AT[p], AT[q]
        u, v = 0.24, 0.8
        a = (x0 + u * (x1 - x0), y0 + u * (y1 - y0))
        b = (x0 + v * (x1 - x0), y0 + v * (y1 - y0))
        c.arrow(a, b, color="accent", width=1.0)
        c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), s, pos=pos, size="footnotesize", gap=4)
