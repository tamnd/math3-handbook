"""G14, Chapter 10, fig:adrc-double. The double complex C^{p,q} of a surface with a cover by three affine sets."""

from mhb.figlib import FULL, figure

DX, DY = 2.6, 1.35
A, B = 0.62, 0.36                     # half the size of the place for one term

ALT = ("Nine terms C^{p,q} in a square, with p from 0 to 2 to the right and q from 0 to 2 upwards. Arrows d go to the right. "
       "Arrows for the Cech differential go up, with a plus sign for p = 0 and p = 2 and a minus sign for p = 1. "
       "Dashed diagonals join the terms with the same sum p + q = n, for n from 0 to 4.")

SIGN = {p: (-1) ** p for p in range(3)}
# d after the vertical map and the vertical map after d must cancel in every square.
assert all(SIGN[p] + SIGN[p + 1] == 0 for p in range(2))


@figure("g14-adrc-double", size=(FULL, 2.6), alt=ALT)
def double(c):
    for p in range(3):
        for q in range(3):
            x, y = p * DX, q * DY
            c.label((x, y), f"C^{{{p},{q}}}", pos="center")
            if p < 2:
                c.arrow((x + A, y), (x + DX - A, y), color="series1", width=1.0)
                c.label((x + DX / 2, y + 0.03), "d", pos="above", size="footnotesize", color="series1")
            if q < 2:
                c.arrow((x, y + B), (x, y + DY - B), color="series2", width=1.0)
                s = "-" if SIGN[p] < 0 else ""
                c.label((x + 0.06, y + DY / 2), s + r"\check{d}", pos="right", size="footnotesize", color="series2")
            if p < 2 and q > 0:
                f, g = 0.3, 0.7
                c.segment((x + f * DX, y - f * DY), (x + g * DX, y - g * DY), color="muted", width=0.8, dash="dashed")
    for n in range(5):
        p, q = (n, 0) if n <= 2 else (2, n - 2)
        x, y = p * DX, q * DY
        f, g = 0.27, 0.42
        c.segment((x + f * DX, y - f * DY), (x + g * DX, y - g * DY), color="muted", width=0.8, dash="dashed")
        c.label((x + g * DX, y - g * DY), f"n = {n}", pos="below right", size="footnotesize", color="muted")
