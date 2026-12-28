"""G14, Chapter 5, fig:sdua-local-global. The page E_2 for F and G(m), for a general m and for a large m, with i = 2."""

import numpy as np

from mhb.figlib import FULL, figure

I, P, Q = 2, 4, 4        # the degree i, and the numbers of columns and rows


def target(p, q, r):
    return p + r, q - r + 1


assert target(0, I, 2) == (2, 1) and target(0, I, 3) == (3, 0)
# In the rows q <= i the places with p > 0 are empty, so the diagonal p + q = i has one term.
assert [(p, I - p) for p in range(I + 1) if p == 0] == [(0, I)]

ALT = ("Two grids of places with the coordinates p from 0 to 3 and q from 0 to 3, and a tinted diagonal p + q = i "
       "for i = 2. Left: all places are filled, and an arrow d_2 goes from the place (0, 2) to the place (2, 1). "
       "Right: in the rows q = 0, 1, 2 only the column p = 0 is filled and the other places show the number 0. The "
       "row above them is filled. The arrow d_2 ends at a 0.")


@figure("g14-sdua-local-global", size=(FULL, 2.25), alt=ALT)
def local_global(c):
    u, v = 1.25, 0.95
    for o, large in ((0.0, False), (7.4, True)):
        way = np.array([u, -v]) / np.hypot(u, v)
        side = 0.25 * np.array([-way[1], way[0]])
        a, b = np.array([o, I * v]) - 0.35 * way, np.array([o + I * u, 0]) + 0.35 * way
        c.region([a - side, a + side, b + side, b - side], color="accent", k=0.86)
        for p in range(P):
            c.label((o + u * p, -0.5), str(p), pos="below", size="footnotesize", color="muted")
            for q in range(Q):
                at = (o + u * p, v * q)
                if large and p > 0 and q <= I:
                    c.label(at, "0", pos="center", size="footnotesize")
                else:
                    c.point(at, color="accent" if (p, q) == (0, I) else "ink", r=2.6 if (p, q) == (0, I) else 1.9)
        for q in range(Q):
            c.label((o - 0.75, v * q), "i" if q == I else str(q), pos="center", size="footnotesize", color="muted")
        c.label((o + u * (P - 1) + 0.55, -0.5), "p", pos="below", size="footnotesize", color="muted")
        c.label((o - 0.75, v * (Q - 1) + 0.42), "q", pos="above", size="footnotesize", color="muted")
        a, b = (o, I * v), (o + 2 * u, v)
        s = [(a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])) for t in (0.09, 0.9)]
        c.arrow(*s, color="accent", width=1.1)
        c.label((o + 1.35 * u, 1.38 * v), "d_2", pos="above right", size="small", color="accent")
