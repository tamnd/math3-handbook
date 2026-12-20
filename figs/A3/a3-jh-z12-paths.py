"""A3, Chapter 9, fig:jh-z12-paths. The three composition series of Z/12 as the three paths down its lattice.

The subgroups of Z/12 are the six subgroups <12/d> of order d, placed as in fig:cos-lattice-z12. A composition
series is a path from the top to the bottom with a step of prime index each time. The program lists all such paths,
checks that there are three, and draws one in each panel with the factors on its steps.
"""

import math

from mhb.figlib import FULL, figure

N = 12
DIVS = [1, 2, 3, 4, 6, 12]
POS = {1: (0, 0), 2: (-0.8, 1), 3: (0.8, 1), 4: (-0.8, 2), 6: (0.8, 2), 12: (0, 3)}
EDGES = [(d, e) for d in DIVS for e in DIVS if e % d == 0 and e // d in (2, 3)]


def paths(d):
    if d == 1:
        return [[1]]
    return [[d] + p for e in DIVS if (e, d) in EDGES for p in paths(e)]


PATHS = sorted(paths(N), key=lambda p: [-x for x in p])
assert PATHS == [[12, 6, 3, 1], [12, 6, 2, 1], [12, 4, 2, 1]]
FACT = [[p[i] // p[i + 1] for i in range(3)] for p in PATHS]
assert all(sorted(f) == [2, 2, 3] for f in FACT)

ALT = ("Three copies of the lattice of the six subgroups of Z/12. In each copy one path from Z/12 at the top to the "
       "trivial subgroup at the bottom is coloured, with the factor groups on its steps. The paths go through the "
       "orders 6 and 3, through 6 and 2, and through 4 and 2, with the factors Z/2, Z/2, Z/3, then Z/2, Z/3, Z/2, "
       "then Z/3, Z/2, Z/2.")


def name(d):
    return r"\mathbb{Z}/12" if d == N else (r"\{0\}" if d == 1 else rf"\langle {N // d}\rangle")


@figure("a3-jh-z12-paths", size=(FULL, 2.2), panels=3, alt=ALT)
def z12(*cs):
    for c, p, f in zip(cs, PATHS, FACT):
        for d, e in EDGES:
            c.segment(POS[d], POS[e], color="light", width=0.6)
        for i in range(3):
            a, b = POS[p[i]], POS[p[i + 1]]
            c.segment(a, b, color="series1", width=1.6)
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            side = "left" if mid[0] < 0 or (mid[0] == 0 and a[0] < 0) else "right"
            if a[0] * b[0] < 0:                    # a step across the middle: put the label square to it
                nx, ny = b[1] - a[1], a[0] - b[0]
                side = math.degrees(math.atan2(ny, nx) if nx > 0 else math.atan2(-ny, -nx))
            c.label(mid, rf"\mathbb{{Z}}/{f[i]}", pos=side, size="scriptsize", color="series1")
        for d in DIVS:
            c.point(POS[d], color="ink", r=1.6)
            side = "left" if POS[d][0] < 0 else ("right" if POS[d][0] > 0 else ("above" if d == N else "below"))
            c.label(POS[d], name(d), pos=side, size="scriptsize")
        c.caption = ", ".join(rf"$\mathbb{{Z}}/{x}$" for x in f)
