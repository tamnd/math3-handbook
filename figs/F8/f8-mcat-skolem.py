"""F8, Chapter 11, fig:mcat-skolem. Midpoints over an indiscernible sequence in a dense order.

The formulas about f(x, y) = (x + y)/2 that hold for all increasing triples of b_n = 3^n pass to the indiscernible
sequence. The program checks the two formulas of the example for the triples with entries below 40, and it reads the
order of the ten points of the picture from the numbers b_n.
"""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import FULL, figure

b = [Fraction(3) ** n for n in range(40)]
f = lambda x, y: (x + y) / 2
for x, y, z in combinations(b, 3):
    assert y < f(x, z) < z and f(x, z) < f(y, z)

POINTS = [((i,), b[i]) for i in range(4)] + [((i, j), f(b[i], b[j])) for i, j in combinations(range(4), 2)]
ORDER = [key for key, _ in sorted(POINTS, key=lambda p: p[1])]
assert ORDER == [(0,), (0, 1), (1,), (0, 2), (1, 2), (2,), (0, 3), (1, 3), (2, 3), (3,)]
# The same order comes out for every choice of four members of the sequence.
for q in combinations(range(12), 4):
    pts = [((i,), b[q[i]]) for i in range(4)] + [((i, j), f(b[q[i]], b[q[j]])) for i, j in combinations(range(4), 2)]
    assert [k for k, _ in sorted(pts, key=lambda p: p[1])] == ORDER

ALT = ("A horizontal line with ten points. From left to right: a_0, f(a_0, a_1), a_1, f(a_0, a_2), f(a_1, a_2), a_2, "
       "f(a_0, a_3), f(a_1, a_3), f(a_2, a_3), a_3. The four points a_i are filled, the six values of f are hollow. "
       "Above each value of f stands its name, and two lines join the name to its arguments below.")


@figure("f8-mcat-skolem", size=(FULL * 0.95, 2.5), alt=ALT)
def skolem(c):
    dx, up = 1.5, 2.3
    x = {key: k * dx for k, key in enumerate(ORDER)}
    c.arrow((-0.8, 0), (9 * dx + 0.9, 0), width=0.8)
    for key in ORDER:
        if len(key) == 2:
            for i in key:
                c.segment((x[key], up), (x[(i,)], 0), color="muted", width=0.5)
    for key in ORDER:
        if len(key) == 1:
            c.point((x[key], 0), r=2.6)
            c.label((x[key], 0), f"a_{key[0]}", pos="below", size="footnotesize", gap=5)
        else:
            c.segment((x[key], 0), (x[key], up), color="accent", width=0.6, dash="dashed")
            c.point((x[key], 0), r=2.4, color="accent", hollow=True)
            c.label((x[key], up), f"f(a_{key[0]}, a_{key[1]})", pos="above", size="scriptsize", gap=3, color="accent")
