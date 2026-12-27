"""N23, Chapter 11, fig:melh-dictionary. The poles of pi/sin(pi s) and the terms of 1/(1 + x) at 0 and at infinity.

The program computes the residues from values near the poles and checks that a pole at s gives the term r x^(-s) at 0 for s <= 0
and the term -r x^(-s) at infinity for s >= 1, where r is the residue.
"""

import math

from mhb.figlib import FULL, figure, tint

H = 1e-6
RES = {k: round(H * (math.pi / math.sin(math.pi * (k + H)))) for k in range(-3, 5)}
LEFT = {0: "1", -1: "-x", -2: "x^2", -3: "-x^3"}
RIGHT = {1: r"\tfrac1x", 2: r"-\tfrac{1}{x^2}", 3: r"\tfrac{1}{x^3}", 4: r"-\tfrac{1}{x^4}"}
assert [RES[k] for k in range(-3, 5)] == [-1, 1, -1, 1, -1, 1, -1, 1]
assert abs(sum(RES[k] * 0.1 ** -k for k in LEFT) - 1 / 1.1) < 1e-3
assert abs(sum(-RES[k] * 10.0 ** -k for k in RIGHT) - 1 / 11) < 1e-3
for _k, _t in {**LEFT, **RIGHT}.items():
    assert _t.startswith("-") == ((RES[_k] if _k <= 0 else -RES[_k]) < 0)

ALT = ("The real axis with a shaded strip between 0 and 1. Crosses mark the poles at minus 3, minus 2, minus 1, 0 and at 1, 2, "
       "3, 4. Above the crosses from right to left at 0, minus 1, minus 2, minus 3 stand 1, minus x, x squared, minus x cubed. "
       "Above 1, 2, 3, 4 stand one over x, minus one over x squared, one over x cubed, minus one over x to the fourth. Below "
       "the axis stand the residues, minus 1 and 1 in turn, from minus 1 at minus 3 to 1 at 4.")


@figure("n23-melh-dictionary", size=(FULL, 1.75), aspect="auto", alt=ALT)
def dictionary(c):
    c.view(-4.6, 5.0, -1.75, 1.75)
    c.path([(0, -1.6), (1, -1.6), (1, 1.6), (0, 1.6)], color=None, closed=True, fill=tint("series1", 0.85), layer=1)
    for x in (0, 1):
        c.segment((x, -1.6), (x, 1.6), color="muted", width=0.5, dash="dashed")
    c.arrow((-3.7, 0), (4.8, 0), color="muted", width=0.7)
    for k, r in RES.items():
        col = "series3" if k <= 0 else "series2"
        c.segment((k - 0.09, -0.16), (k + 0.09, 0.16), color=col, width=1.4)
        c.segment((k - 0.09, 0.16), (k + 0.09, -0.16), color=col, width=1.4)
        c.label((k, 0.95), LEFT.get(k) or RIGHT[k], pos="center", size="small", color=col, halo=True)
        c.label((k, -0.58), str(k), pos="center", size="footnotesize", halo=True)
        c.label((k, -1.22), str(r), pos="center", size="footnotesize", color=col, halo=True)
    c.label((-4.55, 0.95), r"\text{term}", pos="right", size="footnotesize", gap=0)
    c.label((-4.55, -0.58), "s", pos="right", size="footnotesize", gap=0)
    c.label((-4.55, -1.22), r"\text{residue}", pos="right", size="footnotesize", gap=0)
