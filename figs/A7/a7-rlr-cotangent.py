"""A7, Chapter 11, fig:rlr-cotangent. The monomials of k[x, y] and the layer m/m^2.

The program checks that a product of two monomials of positive degree has degree at least 2 and that every monomial
of degree at least 2 is such a product, so m^2 holds exactly these monomials.
"""

from mhb.figlib import WIDE, figure, tint

N = 4
MON = [(i, j) for i in range(N) for j in range(N)]
M = [m for m in MON if sum(m) >= 1]
M2 = {(a + c, b + d) for a, b in M for c, d in M}
assert {m for m in MON if m in M2} == {m for m in MON if sum(m) >= 2}
LAYER = [m for m in M if m not in M2]
assert sorted(LAYER) == [(0, 1), (1, 0)]


def name(i, j):
    part = lambda v, e: "" if e == 0 else v if e == 1 else f"{v}^{e}"
    return part("x", i) + part("y", j) or "1"


ALT = ("A square grid of sixteen cells with the monomials from 1 at the lower left to x cubed y cubed at the upper right. "
       "The cells of x and y are in the accent colour and marked as m modulo m squared. The thirteen cells of degree "
       "at least 2 are grey and marked as m squared. The cell of 1 is white.")


@figure("a7-rlr-cotangent", size=(WIDE * 0.62, 2.4), alt=ALT)
def cotangent(c):
    for i, j in MON:
        fill = None if i + j == 0 else tint("accent", 0.55) if (i, j) in LAYER else tint("muted", 0.8)
        c.polygon([(i - 0.5, j - 0.5), (i + 0.5, j - 0.5), (i + 0.5, j + 0.5), (i - 0.5, j + 0.5)], fill=fill,
                  color="muted", width=0.4)
        c.label((i, j), name(i, j), pos="center", size="footnotesize")
    c.label((N - 0.5, 2), r"\mathfrak{m}^2", pos="right", size="small", color="ink", gap=6)
    c.label((-0.5, 1), r"\mathfrak{m}/\mathfrak{m}^2", pos="left", size="small", color="accent", gap=6)
    c.label((1, -0.5), r"\mathfrak{m}/\mathfrak{m}^2", pos="below", size="small", color="accent", gap=4)
