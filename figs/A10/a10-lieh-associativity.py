"""A10, Chapter 7, fig:lieh-associativity. The five products of four elements around a pentagon.

Each arrow goes from (p q) r to p (q r) inside a product, and its label is the difference. The program checks the five
labels for a random product on Z^3 that is not associative.
"""

from math import cos, radians, sin
from random import Random

from mhb.figlib import FULL, figure

rng = Random(7)
C = [[[rng.randint(-3, 3) for _ in range(3)] for _ in range(3)] for _ in range(3)]


def m(u, v):
    return tuple(sum(C[i][j][k] * u[i] * v[j] for i in range(3) for j in range(3)) for k in range(3))


def sub(u, v):
    return tuple(p - q for p, q in zip(u, v))


def as_(u, v, w):
    return sub(m(m(u, v), w), m(u, m(v, w)))


a, b, c_, d = [tuple(rng.randint(-3, 3) for _ in range(3)) for _ in range(4)]
V = {"L": m(m(m(a, b), c_), d), "T1": m(m(a, m(b, c_)), d), "T2": m(a, m(m(b, c_), d)), "R": m(a, m(b, m(c_, d))),
     "B": m(m(a, b), m(c_, d))}
LABEL = {("L", "T1"): (m(as_(a, b, c_), d), r"\operatorname{as}(a, b, c)\,d", "left"),
         ("T1", "T2"): (as_(a, m(b, c_), d), r"\operatorname{as}(a, bc, d)", "above"),
         ("T2", "R"): (m(a, as_(b, c_, d)), r"a\operatorname{as}(b, c, d)", "right"),
         ("L", "B"): (as_(m(a, b), c_, d), r"\operatorname{as}(ab, c, d)", "below left"),
         ("B", "R"): (as_(a, b, m(c_, d)), r"\operatorname{as}(a, b, cd)", "below right")}
for (p, q), (value, _, _) in LABEL.items():
    assert sub(V[p], V[q]) == value != (0, 0, 0)

NAME = {"L": "((ab)c)d", "T1": "(a(bc))d", "T2": "a((bc)d)", "R": "a(b(cd))", "B": "(ab)(cd)"}
ANGLE = {"L": 198, "T1": 126, "T2": 54, "R": -18, "B": 270}
POS = {k: (2.7 * cos(radians(t)), 1.55 * sin(radians(t))) for k, t in ANGLE.items()}
ALT = ("A pentagon with the five products of a, b, c, d at its corners. Three arrows go over the top from ((ab)c)d "
       "to a(b(cd)), through (a(bc))d and a((bc)d). Two arrows go below through (ab)(cd). Each arrow has an "
       "associator as its label.")


@figure("a10-lieh-associativity", size=(FULL, 2.9), alt=ALT)
def pentagon(c):
    for k, p in POS.items():
        c.label(p, NAME[k], pos="center")
    for (p, q), (_, t, side) in LABEL.items():
        (x0, y0), (x1, y1) = POS[p], POS[q]
        if (p, q) == ("T1", "T2"):
            s, e = (x0 + 0.72, y0), (x1 - 0.72, y1)
        else:
            u = (0.3 if (p, q) not in (("L", "B"), ("B", "R")) else 0.28)
            s, e = (x0 + u * (x1 - x0), y0 + u * (y1 - y0)), (x1 - u * (x1 - x0), y1 - u * (y1 - y0))
        c.arrow(s, e, color="accent", width=1.0)
        c.label(((s[0] + e[0]) / 2, (s[1] + e[1]) / 2), t, pos=side, size="small", gap=6)
