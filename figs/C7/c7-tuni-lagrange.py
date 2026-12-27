"""C7, Chapter 7, fig:tuni-lagrange. The Lagrangian bound of a knapsack with a second condition, as the upper border of 19 lines.

Each set that fits into the knapsack gives the line value + price * (7 - hours). The program checks the corners of the border at 1/4
and 3, the smallest bound 74, the best value 65 and the value 394/5 of the linear relaxation, which it finds from its corners."""

from fractions import Fraction as F
from itertools import combinations, product

from mhb.figlib import FULL, figure

V, W, H = (36, 23, 29, 14, 41), (7, 4, 6, 3, 8), (2, 3, 2, 3, 6)


def dot(a, x):
    return sum(p * q for p, q in zip(a, x))


SETS = [x for x in product((0, 1), repeat=5) if dot(W, x) <= 15]
LINES = sorted({(dot(V, x), 7 - dot(H, x)) for x in SETS})


def L(t):
    return max(v + s * t for v, s in LINES)


assert len(SETS) == 19 and max(dot(V, x) for x in SETS if dot(H, x) <= 7) == 65
for lo, hi, (v, s) in ((F(0), F(1, 4), (78, -5)), (F(1, 4), F(3), (77, -1)), (F(3), F(6), (65, 3))):
    assert L(lo) == v + s * lo and L(hi) == v + s * hi and (v, s) in LINES
assert L(3) == 74

# the relaxation: the point attains 394/5, and two prices prove that nothing is larger
x = (F(1), F(1), F(2, 5), F(0), F(1, 5))
assert dot(W, x) == 15 and dot(H, x) == 7 and dot(V, x) == F(394, 5)
best = None
for i in range(5):
    for j in range(i):
        d = W[i] * H[j] - W[j] * H[i]
        if d:
            y1, y2 = F(V[i] * H[j] - V[j] * H[i], d), F(W[i] * V[j] - W[j] * V[i], d)
            if y1 >= 0 and y2 >= 0:
                total = 15 * y1 + 7 * y2 + sum(max(0, V[k] - y1 * W[k] - y2 * H[k]) for k in range(5))
                best = total if best is None else min(best, total)
assert best == F(394, 5)

ALT = ("A plane with the price from 0 to 5 and the bound from 55 to 85. Nineteen thin lines. The thick upper border goes from (0, 78) to (1/4, 76.75), "
       "then down to a filled dot at (3, 74), then up to (5, 80). A dashed horizontal line at 78.8 has the label relaxation, and a dotted "
       "horizontal line at 65 has the label best.")


@figure("c7-tuni-lagrange", size=(FULL, 2.7), alt=ALT, aspect="auto")
def lagrange(c):
    c.view(-0.55, 6.3, 50.5, 87)
    c.axes(0, 5.2, 55, 86, xlabel=r"\lambda", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[60, 65, 70, 75, 80], origin=(0, 55), zero=False)
    for v, s in LINES:
        cut = sorted([(55 - v) / s, (86 - v) / s]) if s else [0.0, 5.0]
        lo, hi = max(0.0, cut[0]), min(5.0, cut[1])
        if hi > lo and 55 <= v + s * (lo + hi) / 2 <= 86:
            c.segment((lo, v + s * lo), (hi, v + s * hi), color="muted", width=0.45)
    c.segment((0, 78.8), (5.05, 78.8), color="ink", width=1.0, dash="dashed")
    c.segment((0, 65), (5.05, 65), color="ink", width=1.1, dash="dotted")
    c.polyline([(0, 78), (0.25, 76.75), (3, 74), (5, 80)], color="accent", width=2.0)
    c.point((3, 74), color="accent", r=2.4)
    c.label((3, 74), "(3, 74)", pos="below", color="accent", size="footnotesize")
    c.text((5.1, 78.4), "relaxation", pos="right", size="footnotesize")
    c.text((5.1, 65), "best", pos="right", size="footnotesize")
    c.label((5.0, 80.9), r"L(\lambda)", pos="right", color="accent", size="footnotesize")
