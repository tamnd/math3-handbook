"""G17, Chapter 7, fig:amen-radial.

The function q(x) = 3^(-|x|/2) on the tree of F_2. The disc at x has the radius R q(x), so its area is proportional to
q(x)^2. The program checks Aq = (sqrt 3)/2 q outside 1 and the area 4/3 of each sphere.
"""

import math

from mhb.figlib import WIDE, figure, tint

DEPTH, SHRINK, R = 4, 0.5, 0.3
STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}

POS, LEVEL, step = {"": (0.0, 0.0)}, [""], 1.0
for _ in range(DEPTH):
    new = []
    for w in LEVEL:
        for s, (i, j) in STEP.items():
            if not w or s != w[-1].swapcase():
                POS[w + s] = (POS[w][0] + step * i, POS[w][1] + step * j)
                new.append(w + s)
    LEVEL, step = new, step * SHRINK
Q = {w: 3 ** (-len(w) / 2) for w in POS}
for w in POS:
    if len(w) < DEPTH:
        mean = sum(Q[w[:-1]] if w and s == w[-1].swapcase() else Q[w + s] for s in STEP) / 4
        assert abs(mean - (math.sqrt(3) / 2 * Q[w] if w else 1 / math.sqrt(3))) < 1e-12
for k in range(1, DEPTH + 1):
    assert abs(sum(Q[w] ** 2 for w in POS if len(w) == k) - 4 / 3) < 1e-12
ALT = ("A tree with four edges at each point and a disc at each point. The largest disc is in the middle. The discs become "
       "smaller with the distance from the middle, and their number grows.")


@figure("g17-amen-radial", size=(WIDE, 3.2), alt=ALT)
def radial(c):
    size = max(x for x, _ in POS.values()) + 0.05
    c.view(-size, size, -size, size)
    for w, p in POS.items():
        if w:
            c.path([POS[w[:-1]], p], color="muted", width=0.6)
    for w, p in POS.items():
        c.circle(p, R * Q[w], n=48 if len(w) < 3 else 20, color="accent", width=0.8 if len(w) < 3 else 0.5,
                 fill=tint("accent", 0.75))
    c.label((0, 0), "1", pos="center", gap=0)
    c.label(POS["a"], r"3^{-1/2}", pos=(0.24, 0.26), size="footnotesize")
