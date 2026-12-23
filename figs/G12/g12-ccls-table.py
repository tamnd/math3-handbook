"""G12, Chapter 10, fig:ccls-table.

The simple types with rank at most 8, by rank and dimension, with a logarithmic scale for the dimension.

The program counts the positive roots of each type from its Cartan matrix and checks the dimension rank + |Phi|.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def cartan(kind, n):
    A = 2 * np.eye(n, dtype=int)
    edges = [(i, i + 1) for i in range(n - 1)]
    if kind == "D":
        edges[-1] = (n - 3, n - 1)
    if kind == "E":
        edges = [(0, 2), (1, 3)] + [(i, i + 1) for i in range(2, n - 1)]
    for i, j in edges:
        A[i, j] = A[j, i] = -1
    if kind == "B":
        A[n - 2, n - 1] = -2
    if kind == "C":
        A[n - 1, n - 2] = -2
    if kind == "F":
        A[1, 2] = -2
    if kind == "G":
        A[0, 1] = -3
    return A


def dimension(kind, n):
    """n plus twice the number of the positive roots, which we get from the simple ones by reflections."""
    A = cartan(kind, n)
    roots, new = set(), [tuple(int(i == j) for j in range(n)) for i in range(n)]
    while new:
        roots |= set(new)
        out = set()
        for r in new:
            for i in range(n):
                s = list(r)
                s[i] -= int(np.dot(r, A[:, i]))
                if min(s) >= 0 and tuple(s) not in roots:
                    out.add(tuple(s))
        new = list(out)
    return n + 2 * len(roots)


FAMILY = {"A": (1, lambda n: n * (n + 2)), "B": (2, lambda n: n * (2 * n + 1)), "D": (4, lambda n: n * (2 * n - 1))}
for kind, (first, f) in FAMILY.items():
    assert all(dimension(kind, n) == f(n) for n in range(first, 9))
assert all(dimension("C", n) == n * (2 * n + 1) for n in range(3, 9))
EXTRA = {("G", 2): 14, ("F", 4): 52, ("E", 6): 78, ("E", 7): 133, ("E", 8): 248}
assert all(dimension(*k) == v for k, v in EXTRA.items())
STYLE = {"A": ("accent", "solid"), "B": ("ink", "solid"), "D": ("muted", "dashed")}
ALT = ("A diagram with the rank from 1 to 8 and the dimension from 3 to 248. Three rising curves of points belong to the "
       "classical types. Five squares lie on or above the curves.")


def at(n, d):
    return np.array([n, 2.6 * math.log10(d / 3)])


@figure("g12-ccls-table", size=(FULL, 3.0), alt=ALT)
def picture(c):
    top = 2.6 * math.log10(300 / 3)
    c.axes(0.5, 8.3, 0, top, xlabel=r"\text{rank}", ylabel=r"\dim", xticks=list(range(1, 9)),
           yticks=[2.6 * math.log10(d / 3) for d in (3, 10, 30, 100, 248)], yticklabels=["3", "10", "30", "100", "248"],
           origin=(0.5, 0), zero="", over=0.3)
    for kind, (first, f) in FAMILY.items():
        color, dash = STYLE[kind]
        c.path([at(x, f(x)) for x in np.linspace(first, 8, 60)], color=color, dash=dash, width=0.9)
        for n in range(first, 9):
            c.point(at(n, f(n)), color=color, r=1.8)
    c.label(at(8, 80), "A_n", pos="right", gap=6, color="accent")
    c.label(at(8, 112), "D_n", pos="right", gap=6, color="muted")
    c.label(at(8, 148), "B_n, C_n", pos="right", gap=6)
    for (kind, n), d in EXTRA.items():
        p, s = at(n, d), 0.09
        c.path([p + (-s, -s), p + (s, -s), p + (s, s), p + (-s, s)], closed=True, color="ink", width=0.9)
        c.label(p, f"{kind}_{n}", pos="above left" if n != 6 else "above", gap=6)
