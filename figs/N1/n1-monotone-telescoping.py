"""N1, Chapter 10, fig:ri-monotone-telescoping. For an increasing function the strips of the gap stack into one column.

The function f(x) = 0.3 + 0.3 x + 0.15 x^2 increases on [a, b] = [0, 3]. With six equal pieces of width h = 0.5, the
strip over [x_{k-1}, x_k] between the lower and the upper rectangle has the height f(x_k) - f(x_{k-1}). Moved to the
right, the six strips stack into one column of width h and height f(b) - f(a) = 2.25, so U - L = h (f(b) - f(a)).
The program checks the telescoping sum with fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style


def f(x):
    return Fr(3, 10) + Fr(3, 10) * x + Fr(3, 20) * x * x


N, H = 6, Fr(1, 2)
XS = [k * H for k in range(N + 1)]
gaps = [f(XS[k]) - f(XS[k - 1]) for k in range(1, N + 1)]
assert all(g > 0 for g in gaps) and sum(gaps) == f(Fr(3)) - f(Fr(0)) == Fr(9, 4)
X0 = 3.6
COLS = ["accent", "grey"]


@figure("n1-monotone-telescoping", size=(FULL, 2.2), aspect="auto", alt="An increasing curve over six strips. Over each strip a small rectangle lies between the lower and the upper step; on the right the six small rectangles are stacked in one column whose height is f(b) minus f(a).")
def telescoping(c):
    c.axes(0, 4.4, 0, 2.8, xlabel="x", ylabel="y", xticks=[0, 3], xticklabels=[r"$a$", r"$b$"], yticks=[0.3, 2.55], yticklabels=[r"$f(a)$", r"$f(b)$"])
    for k in range(1, N + 1):
        x0, x1 = float(XS[k - 1]), float(XS[k])
        lo, hi = float(f(XS[k - 1])), float(f(XS[k]))
        c.region([(x0, 0), (x1, 0), (x1, lo), (x0, lo)], color="light", k=0.3, edge="ink", width=style.CONSTR)
        c.region([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], color=COLS[k % 2], k=0.55, edge="ink", width=style.CONSTR)
        c.region([(X0, lo), (X0 + 0.5, lo), (X0 + 0.5, hi), (X0, hi)], color=COLS[k % 2], k=0.55, edge="ink", width=style.CONSTR)
    c.function(lambda x: float(f(x)), 0, 3.1)
    for y in (0.3, 2.55):
        c.segment((0, y), (X0, y), color="muted", width=style.CONSTR, dash="dashed")
    c.brace((X0 + 0.5, 2.55), (X0 + 0.5, 0.3), r"f(b) - f(a)", size="footnotesize")
    c.brace((X0 + 0.5, 0.25), (X0, 0.25), "h", size="footnotesize")
