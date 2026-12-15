"""S15, Chapter 3, fig:poly-mono-product.

A rectangle 2x by 3x split into 2 * 3 = 6 squares of side x; one square shaded. So (2x)(3x) = 6x^2.
"""
from mhb.figlib import HALF, figure, style

R, C = 2, 3
assert R * C == 6


@figure("s15-poly-mono-product", size=(HALF, 1.6), alt="A rectangle three squares wide and two squares high. Each small square has the side x and the area x squared. One square is shaded. A brace below says 3x and a brace on the left says 2x.")
def mono(c):
    c.region([(0, R - 1), (1, R - 1), (1, R), (0, R)], color="accent", k=0.8)
    for i in range(C + 1):
        c.segment((i, 0), (i, R), color="ink", width=style.VECTOR if i in (0, C) else style.CONSTR)
    for j in range(R + 1):
        c.segment((0, j), (C, j), color="ink", width=style.VECTOR if j in (0, R) else style.CONSTR)
    for i in range(C):
        for j in range(R):
            c.label((i + 0.5, j + 0.5), "x^2", pos="center", size="footnotesize")
    c.brace((C, -0.08), (0, -0.08), "3x", size="footnotesize")
    c.brace((-0.08, 0), (-0.08, R), "2x", size="footnotesize")
    c.brace((0, R + 0.08), (1, R + 0.08), "x", size="scriptsize", color="accent")
