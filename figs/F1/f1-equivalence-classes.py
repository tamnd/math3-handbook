"""F1, Chapter 6, fig:equivalence-classes. The set {1, ..., 12} cut into the classes of "same remainder on division by 4".

An oval holds twelve dots in four slices; each slice is one class, and the class of 5 is shaded. The method: the
program forms the classes from the relation a ~ b when 4 divides a - b, checks that they are four disjoint sets of
three elements whose union is the whole set, and puts each class in its own slice.
"""

import math

import numpy as np

from mhb.figlib import figure, style

A = list(range(1, 13))
CLASSES = []
for a in A:
    cl = frozenset(b for b in A if (a - b) % 4 == 0)
    if cl not in CLASSES:
        CLASSES.append(cl)
CLASSES.sort(key=min)
assert len(CLASSES) == 4 and all(len(k) == 3 for k in CLASSES) and set().union(*CLASSES) == set(A)
assert sum(len(k) for k in CLASSES) == len(A)

RX, RY = 2.4, 1.05
CUTS = [-RX, -1.2, 0.0, 1.2, RX]


def half(x):
    return RY * math.sqrt(max(0.0, 1 - (x / RX) ** 2))


def slice_poly(x0, x1, n=40):
    xs = np.linspace(x0, x1, n)
    top = [(x, half(x)) for x in xs]
    bot = [(x, -half(x)) for x in xs[::-1]]
    return top + bot


ALT = ("An oval cut by three vertical lines into four slices. From left to right the slices hold the dots 1, 5, 9; "
       "2, 6, 10; 3, 7, 11; and 4, 8, 12. The slice of 1, 5 and 9 is shaded, and 5 is marked as its representative.")


@figure("f1-equivalence-classes", size=(3.6, 1.9), alt=ALT)
def classes(c):
    order = [CLASSES[k] for k in (0, 1, 2, 3)]
    for k, cl in enumerate(order):
        x0, x1 = CUTS[k], CUTS[k + 1]
        if 5 in cl:
            c.region(slice_poly(x0, x1), k=0.82)
        xm = (x0 + x1) / 2
        for j, a in enumerate(sorted(cl)):
            p = (xm - 0.12, 0.5 - 0.5 * j)
            col = "accent" if a == 5 else "ink"
            c.point(p, str(a), pos="right", color=col, r=1.8 if a == 5 else 1.6)
    t = np.linspace(0, 2 * math.pi, 160, endpoint=False)
    c.path(np.stack([RX * np.cos(t), RY * np.sin(t)], axis=1), color="ink", closed=True, width=style.VECTOR)
    for x in CUTS[1:-1]:
        c.segment((x, -half(x)), (x, half(x)), color="ink")
    c.label((CUTS[1] / 2 + CUTS[2] / 2, -RY - 0.05), "[5] = \\{1, 5, 9\\}", pos="below", color="accent")
