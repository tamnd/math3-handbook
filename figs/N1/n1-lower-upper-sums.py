"""N1, Chapter 10, fig:ri-lower-upper-sums. The lower and the upper sum of a function for one partition.

The function f(x) = 1 + 1.6 x - 1.05 x^2 + 0.18 x^3 on [0, 4] with the partition P = {0, 0.7, 1.6, 2.3, 3.3, 4}.
(a) Over each piece [x_{k-1}, x_k] a rectangle of height m_k, the infimum of f on the piece; the rectangles lie under
the graph, and their total area is the lower sum L(f, P). (b) Over each piece a rectangle of height M_k, the supremum;
the rectangles cover the region under the graph, and their total area is the upper sum U(f, P). On [0.7, 1.6] the
supremum is taken inside, at the critical point near 1.04, and on [2.3, 3.3] the infimum is taken inside, near 2.85.
The program finds m_k and M_k from the ends and the two critical points, checks them on a fine grid, and checks
L(f, P) < U(f, P).
"""

import math

from mhb.figlib import FULL, figure, style


def f(x):
    return 1 + 1.6 * x - 1.05 * x * x + 0.18 * x ** 3


P = [0, 0.7, 1.6, 2.3, 3.3, 4]
D = math.sqrt(2.1 ** 2 - 4 * 0.54 * 1.6)
CRIT = [(2.1 - D) / 1.08, (2.1 + D) / 1.08]
assert abs(CRIT[0] - 1.040) < 1e-3 and abs(CRIT[1] - 2.849) < 1e-3


def ext(lo, hi):
    vals = [f(lo), f(hi)] + [f(c) for c in CRIT if lo < c < hi]
    return min(vals), max(vals)


M = [ext(P[k - 1], P[k]) for k in range(1, len(P))]
for k in range(1, len(P)):
    grid = [f(P[k - 1] + (P[k] - P[k - 1]) * i / 400) for i in range(401)]
    assert abs(min(grid) - M[k - 1][0]) < 1e-4 and abs(max(grid) - M[k - 1][1]) < 1e-4
L = sum(m * (P[k + 1] - P[k]) for k, (m, _) in enumerate(M))
U = sum(s * (P[k + 1] - P[k]) for k, (_, s) in enumerate(M))
assert L < U and abs(L - 5.1874) < 1e-3 and abs(U - 6.6508) < 1e-3


def panel(c, upper):
    c.axes(0, 4.3, 0, 2.4, xlabel="x", ylabel="y", xticks=P, xticklabels=[r"$x_0$", r"$x_1$", r"$x_2$", r"$x_3$", r"$x_4$", r"$x_5$"], yticks=[1, 2])
    for k in range(1, len(P)):
        h = M[k - 1][1] if upper else M[k - 1][0]
        c.region([(P[k - 1], 0), (P[k], 0), (P[k], h), (P[k - 1], h)], color="grey" if upper else "accent",
                 k=0.8 if upper else 0.72, edge="ink", width=style.CONSTR)
    c.function(f, 0, 4.15)


@figure("n1-lower-upper-sums", size=(FULL, 2.0), panels=2, aspect="auto", alt="Two copies of a wavy curve over six partition points. Left: rectangles under the curve, each as high as the lowest point of the curve over its piece. Right: rectangles over the curve, each as high as the highest point over its piece.")
def lower_upper(a, b):
    panel(a, False)
    a.caption = r"the lower sum $L(f, P)$"
    panel(b, True)
    b.caption = r"the upper sum $U(f, P)$"
