"""P3, Chapter 3, fig:indep-percolation. Bond percolation on a 60 x 60 grid below, at and above p = 1/2.

Each bond between neighbouring sites of a 60 x 60 grid is open with probability p, independently (Python's random
with seed 7 for each panel). The open bonds are drawn, those of the largest open cluster in the accent. For
p = 0.4 the clusters are small; for p = 0.6 one cluster crosses the box and holds most of the sites; p = 1/2 is the
critical value of Kesten's theorem. Collinear open bonds in a row are drawn as one segment. The program checks that
the largest cluster at p = 0.6 joins the left side to the right side and the one at p = 0.4 does not.
"""

import random
from collections import Counter

from mhb.figlib import FULL, figure

L = 60
PS = (0.4, 0.5, 0.6)


def find(par, i):
    while par[i] != i:
        par[i] = par[par[i]]
        i = par[i]
    return i


def sample(p):
    rng = random.Random(7)
    hor = [[rng.random() < p for x in range(L - 1)] for y in range(L)]    # (x, y)-(x+1, y)
    ver = [[rng.random() < p for x in range(L)] for y in range(L - 1)]    # (x, y)-(x, y+1)
    par = list(range(L * L))
    for y in range(L):
        for x in range(L - 1):
            if hor[y][x]:
                par[find(par, y * L + x)] = find(par, y * L + x + 1)
    for y in range(L - 1):
        for x in range(L):
            if ver[y][x]:
                par[find(par, y * L + x)] = find(par, (y + 1) * L + x)
    roots = [find(par, i) for i in range(L * L)]
    big = Counter(roots).most_common(1)[0][0]
    return hor, ver, roots, big


DATA = {p: sample(p) for p in PS}
for p, crosses in ((0.6, True), (0.4, False)):
    _, _, roots, big = DATA[p]
    left = {roots[y * L] for y in range(L)}
    right = {roots[y * L + L - 1] for y in range(L)}
    assert (big in left and big in right) == crosses

ALT = ("Three square panels of a 60 by 60 grid with its open bonds. At p = 0.4 the bonds form many small clusters. "
       "At p = 0.5 some clusters are large and branched. At p = 0.6 one cluster in the accent spans the whole box.")


def runs_of(flags):
    """The maximal runs [a, b) of True in a list."""
    out, a = [], None
    for i, f in enumerate(flags + [False]):
        if f and a is None:
            a = i
        elif not f and a is not None:
            out.append((a, i))
            a = None
    return out


def panel(c, p):
    hor, ver, roots, big = DATA[p]
    for y in range(L):
        for on in (False, True):
            flags = [hor[y][x] and (roots[y * L + x] == big) == on for x in range(L - 1)]
            for a, b in runs_of(flags):
                c.segment((a, y), (b, y), color="accent" if on else "muted", width=0.6 if on else 0.35)
    for x in range(L):
        for on in (False, True):
            flags = [ver[y][x] and (roots[y * L + x] == big) == on for y in range(L - 1)]
            for a, b in runs_of(flags):
                c.segment((x, a), (x, b), color="accent" if on else "muted", width=0.6 if on else 0.35)
    c.polygon([(0, 0), (L - 1, 0), (L - 1, L - 1), (0, L - 1)], color="ink", width=0.5)
    c.caption = f"$p = {p}$"


@figure("p3-indep-percolation", size=(FULL, 1.9), panels=3, alt=ALT)
def percolation(a, b, c):
    for ax, p in zip((a, b, c), PS):
        panel(ax, p)
