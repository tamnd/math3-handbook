"""A10, Chapter 7, fig:lieh-complex. The terms of the differential for [x, y] = z.

The program computes d on the exterior powers by the formula eq:lieh-ce-d and draws one arrow for each term.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

G = "xyz"
BRACKET = {("x", "y"): {"z": 1}}


def wedge(first, rest):
    """The product first ^ rest in the sorted basis, as (sign, sorted factors), or None if it is 0."""
    if first in rest:
        return None
    r = sum(1 for v in rest if v < first)
    return (-1) ** r, tuple(sorted((first,) + rest))


def d(w):
    """The terms of d(1 @ w): the first sum as (sign, element of g, target), the second as (coefficient, target)."""
    one = [((-1) ** i, v, w[:i] + w[i + 1:]) for i, v in enumerate(w)]
    two = []
    for i, j in combinations(range(len(w)), 2):
        rest = w[:i] + w[i + 1:j] + w[j + 1:]
        for v, a in BRACKET.get((w[i], w[j]), {}).items():
            s = wedge(v, rest)
            if s:
                two.append(((-1) ** (i + j) * a * s[0], s[1]))
    return one, two


assert d(tuple("xy")) == ([(1, "x", ("y",)), (-1, "y", ("x",))], [(-1, ("z",))])
assert d(tuple("xyz"))[1] == []           # [x, y] ^ z = z ^ z = 0

ALT = ("Four columns with the basis of the exterior powers in the degrees 3, 2, 1 and 0. The first column has x wedge "
       "y wedge z, the second x wedge z, x wedge y and y wedge z, the third x, z and y, and the last one has 1. "
       "Twelve arrows with labels such as x and minus y take out one factor. A dashed colored arrow with the label "
       "minus 1 goes from x wedge y to z.")
DX, DY = 3.1, 1.35
POS = {tuple("xyz"): (0, 0), tuple("xz"): (DX, DY), tuple("xy"): (DX, 0), tuple("yz"): (DX, -DY), ("x",): (2 * DX, DY),
       ("z",): (2 * DX, 0), ("y",): (2 * DX, -DY), (): (3 * DX, 0)}
HALF = {3: 0.72, 2: 0.45, 1: 0.2, 0: 0.2}


@figure("a10-lieh-complex", size=(FULL, 2.6), alt=ALT)
def complex_(c):
    for w, p in POS.items():
        c.label(p, r" \wedge ".join(w) or "1", pos="center")
        one, two = d(w)
        a = (p[0] + HALF[len(w)], p[1])
        for s, v, t in one:
            b = (POS[t][0] - HALF[len(t)] - 0.05, POS[t][1])
            c.arrow(a, b, width=0.7)
            f = 0.3
            c.label((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])), ("-" if s < 0 else "") + v, pos="center",
                    size="scriptsize", halo=True)
        for s, t in two:
            b = (POS[t][0] - HALF[len(t)] - 0.05, POS[t][1])
            c.arrow(a, b, color="accent", width=1.1, dash="dashed")
            c.label(((a[0] + b[0]) / 2 - 0.35, a[1]), f"{s}", pos="above", color="accent", size="scriptsize")
    for q in range(4):
        c.label(((3 - q) * DX, -DY - 0.8), f"V_{q}", pos="center", color="muted")
