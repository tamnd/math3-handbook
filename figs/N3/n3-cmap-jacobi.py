"""N3, Chapter 8, fig:cmap-jacobi.

The Jacobi iteration for 4x + y = 9, 2x + 5y = 9, with the solution (2, 1). One step sends (x, y) to
((9 - y)/4, (9 - 2x)/5). From the origin the iterates are (2.25, 1.8), (1.8, 0.9), (2.025, 1.08), (1.98, 0.99) and
(2.0025, 1.008). The constant for the max norm is max(1/4, 2/5) = 2/5.

The method: exact fractions for the iterates; the program checks the values of the caption and that the max distance
to (2, 1) shrinks by at most 2/5 at each step.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style


def step(p):
    x, y = p
    return ((9 - y) / 4, (9 - 2 * x) / 5)


IT = [(F(0), F(0))]
for _ in range(5):
    IT.append(step(IT[-1]))
assert IT[1:] == [(F(9, 4), F(9, 5)), (F(9, 5), F(9, 10)), (F(81, 40), F(27, 25)), (F(99, 50), F(99, 100)),
                  (F(801, 400), F(126, 125))]
ERR = [max(abs(x - 2), abs(y - 1)) for x, y in IT]
assert all(b <= F(2, 5) * a for a, b in zip(ERR, ERR[1:]))
ALT = ("Axes with x from 0 to 2.6 and y from 0 to 2. A steep line and a flat line cross at the point (2, 1). "
       "Arrows start at the origin and jump to (2.25, 1.8), then to (1.8, 0.9), and then back and forth around "
       "the crossing point with shorter and shorter jumps.")


@figure("n3-cmap-jacobi", size=(FULL * 0.6, 2.3), aspect="equal", alt=ALT)
def jacobi(c):
    c.view(-0.3, 2.95, -0.3, 2.25)
    c.axes(0, 2.75, 0, 2.1, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1, 2])
    c.segment((1.75, 2), (2.25, 0), color="series1", width=style.CURVE)
    c.segment((0, 1.8), (2.75, 0.7), color="series2", width=style.CURVE)
    c.label((1.75, 2), "4x + y = 9", pos="left", size="scriptsize", color="series1")
    c.label((0.3, 1.68), "2x + 5y = 9", pos="above right", size="scriptsize", color="series2")
    pts = [(float(x), float(y)) for x, y in IT]
    for p, q in zip(pts, pts[1:]):
        c.arrow(p, q, color="series3", width=0.7)
    for k, p in enumerate(pts[:3]):
        c.point(p, f"x_{k}", pos=("below left", "above right", "below left")[k], color="series3", r=1.3,
                size="scriptsize")
    c.point((2, 1), r=1.6)
